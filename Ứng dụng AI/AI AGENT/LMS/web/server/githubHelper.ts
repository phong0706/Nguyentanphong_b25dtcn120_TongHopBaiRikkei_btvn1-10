export interface GithubUserInfo {
  login: string;
  name: string | null;
  avatarUrl: string | null;
  htmlUrl: string;
  scopes: string[];
}

export interface GithubRepoSummary {
  id: number;
  name: string;
  fullName: string;
  owner: string;
  defaultBranch: string;
  isPrivate: boolean;
  htmlUrl: string;
  updatedAt: string;
}

export interface GithubFileInput {
  path: string;
  content: string;
}

export interface GithubPushResult {
  ok: true;
  owner: string;
  repo: string;
  branch: string;
  folderPath: string;
  repoUrl: string;
  submitUrl: string;
  pushedFiles: Array<{ path: string; sha: string; htmlUrl: string }>;
}

const GITHUB_API_BASE = "https://api.github.com";

function cleanGithubToken(token: string): string {
  return token
    .trim()
    .replace(/^Bearer\s+/i, "")
    .replace(/^token\s+/i, "")
    .trim();
}

function buildGithubHeaders(token?: string): Record<string, string> {
  const headers: Record<string, string> = {
    Accept: "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
    "User-Agent": "rikkei-lms-studio-local",
  };
  const cleaned = token ? cleanGithubToken(token) : "";
  if (cleaned) {
    headers.Authorization = `Bearer ${cleaned}`;
  }
  return headers;
}

async function parseGithubError(res: Response): Promise<string> {
  const data = (await res.json().catch(() => null)) as Record<string, unknown> | null;
  const msg = typeof data?.message === "string" ? data.message : `GitHub HTTP ${res.status}`;
  const errs = Array.isArray(data?.errors)
    ? data.errors
        .map((e) =>
          e && typeof e === "object" && typeof (e as Record<string, unknown>).message === "string"
            ? String((e as Record<string, unknown>).message)
            : ""
        )
        .filter(Boolean)
    : [];
  return errs.length > 0 ? `${msg} (${errs.join("; ")})` : msg;
}

export async function verifyGithubToken(rawToken: string): Promise<GithubUserInfo> {
  const token = cleanGithubToken(rawToken);
  if (!token) {
    throw new Error("Chưa nhập GitHub Personal Access Token.");
  }

  const res = await fetch(`${GITHUB_API_BASE}/user`, {
    headers: buildGithubHeaders(token),
    signal: AbortSignal.timeout(15_000),
  });

  if (!res.ok) {
    throw new Error(await parseGithubError(res));
  }

  const data = (await res.json()) as Record<string, unknown>;
  const scopesHeader = res.headers.get("x-oauth-scopes") || "";
  const scopes = scopesHeader
    .split(",")
    .map((s) => s.trim())
    .filter(Boolean);

  return {
    login: String(data.login ?? ""),
    name: typeof data.name === "string" ? data.name : null,
    avatarUrl: typeof data.avatar_url === "string" ? data.avatar_url : null,
    htmlUrl: String(data.html_url ?? ""),
    scopes,
  };
}

export async function listGithubRepos(rawToken: string): Promise<GithubRepoSummary[]> {
  const token = cleanGithubToken(rawToken);
  if (!token) {
    throw new Error("Chưa nhập GitHub Personal Access Token.");
  }

  const res = await fetch(
    `${GITHUB_API_BASE}/user/repos?sort=updated&direction=desc&per_page=100&affiliation=owner,collaborator`,
    {
      headers: buildGithubHeaders(token),
      signal: AbortSignal.timeout(20_000),
    }
  );

  if (!res.ok) {
    throw new Error(await parseGithubError(res));
  }

  const list = (await res.json()) as Array<Record<string, unknown>>;
  if (!Array.isArray(list)) return [];

  return list.map((r) => {
    const ownerObj = (r.owner && typeof r.owner === "object"
      ? (r.owner as Record<string, unknown>)
      : {}) as Record<string, unknown>;
    return {
      id: Number(r.id ?? 0),
      name: String(r.name ?? ""),
      fullName: String(r.full_name ?? ""),
      owner: String(ownerObj.login ?? ""),
      defaultBranch: String(r.default_branch ?? "main"),
      isPrivate: Boolean(r.private),
      htmlUrl: String(r.html_url ?? ""),
      updatedAt: String(r.updated_at ?? ""),
    };
  });
}

export async function createGithubRepo(
  rawToken: string,
  params: { name: string; description?: string; isPrivate?: boolean }
): Promise<GithubRepoSummary> {
  const token = cleanGithubToken(rawToken);
  if (!token) throw new Error("Chưa nhập GitHub Token.");

  const safeName = params.name
    .trim()
    .replace(/[^a-zA-Z0-9._-]+/g, "-")
    .replace(/^-+|-+$/g, "");
  if (!safeName) {
    throw new Error("Tên repository không hợp lệ.");
  }

  const res = await fetch(`${GITHUB_API_BASE}/user/repos`, {
    method: "POST",
    headers: {
      ...buildGithubHeaders(token),
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      name: safeName,
      description: params.description || "Rikkei LMS Homework Submission",
      private: Boolean(params.isPrivate),
      auto_init: true,
    }),
    signal: AbortSignal.timeout(20_000),
  });

  if (!res.ok) {
    throw new Error(await parseGithubError(res));
  }

  const r = (await res.json()) as Record<string, unknown>;
  const ownerObj = (r.owner && typeof r.owner === "object"
    ? (r.owner as Record<string, unknown>)
    : {}) as Record<string, unknown>;

  return {
    id: Number(r.id ?? 0),
    name: String(r.name ?? safeName),
    fullName: String(r.full_name ?? ""),
    owner: String(ownerObj.login ?? ""),
    defaultBranch: String(r.default_branch ?? "main"),
    isPrivate: Boolean(r.private),
    htmlUrl: String(r.html_url ?? ""),
    updatedAt: String(r.updated_at ?? new Date().toISOString()),
  };
}

function encodeRepoPath(filePath: string): string {
  return filePath
    .replace(/\\/g, "/")
    .replace(/^\/+|\/+$/g, "")
    .split("/")
    .filter(Boolean)
    .map((seg) => encodeURIComponent(seg))
    .join("/");
}

async function getExistingFileSha(
  token: string,
  owner: string,
  repo: string,
  filePath: string,
  branch: string
): Promise<string | undefined> {
  const url = `${GITHUB_API_BASE}/repos/${encodeURIComponent(owner)}/${encodeURIComponent(
    repo
  )}/contents/${encodeRepoPath(filePath)}?ref=${encodeURIComponent(branch)}`;
  const res = await fetch(url, {
    headers: buildGithubHeaders(token),
    signal: AbortSignal.timeout(12_000),
  });
  if (!res.ok) return undefined;
  const data = (await res.json().catch(() => null)) as Record<string, unknown> | null;
  return typeof data?.sha === "string" ? data.sha : undefined;
}

export async function pushFilesToGithub(
  rawToken: string,
  params: {
    owner?: string;
    repo: string;
    branch?: string;
    folderPath?: string;
    commitMessage?: string;
    files: GithubFileInput[];
    createIfMissing?: boolean;
  }
): Promise<GithubPushResult> {
  const token = cleanGithubToken(rawToken);
  if (!token) throw new Error("Chưa nhập GitHub Token.");
  if (!Array.isArray(params.files) || params.files.length === 0) {
    throw new Error("Không có tệp nào để đẩy lên GitHub.");
  }

  let owner = (params.owner || "").trim();
  let repoName = params.repo.trim();
  if (repoName.includes("/")) {
    const parts = repoName.split("/").filter(Boolean);
    if (parts.length >= 2) {
      owner = parts[0];
      repoName = parts[1];
    }
  }

  if (!owner) {
    const me = await verifyGithubToken(token);
    owner = me.login;
  }

  if (!repoName) {
    throw new Error("Thiếu tên repository GitHub.");
  }

  let branch = (params.branch || "").trim();

  // Check if repo exists; optionally auto-create public repo if requested
  const repoCheckRes = await fetch(
    `${GITHUB_API_BASE}/repos/${encodeURIComponent(owner)}/${encodeURIComponent(repoName)}`,
    {
      headers: buildGithubHeaders(token),
      signal: AbortSignal.timeout(15_000),
    }
  );

  if (repoCheckRes.status === 404) {
    if (params.createIfMissing !== false) {
      const created = await createGithubRepo(token, {
        name: repoName,
        isPrivate: false,
      });
      owner = created.owner || owner;
      repoName = created.name || repoName;
      branch = branch || created.defaultBranch || "main";
      // Wait briefly for GitHub to finish initializing the default branch commit
      await new Promise((r) => setTimeout(r, 1200));
    } else {
      throw new Error(`Không tìm thấy repository ${owner}/${repoName}.`);
    }
  } else if (!repoCheckRes.ok) {
    throw new Error(await parseGithubError(repoCheckRes));
  } else {
    const repoObj = (await repoCheckRes.json()) as Record<string, unknown>;
    if (!branch) {
      branch = typeof repoObj.default_branch === "string" && repoObj.default_branch
        ? repoObj.default_branch
        : "main";
    }
  }

  if (!branch) branch = "main";

  const cleanFolder = (params.folderPath || "")
    .replace(/\\/g, "/")
    .replace(/^\/+|\/+$/g, "");
  const baseMessage = (params.commitMessage || "Submit homework solution").trim();

  const normalizedFiles = params.files
    .map((file) => {
      const relPath = file.path.replace(/\\/g, "/").replace(/^\/+|\/+$/g, "");
      if (!relPath) return null;
      return {
        fullPath: cleanFolder ? `${cleanFolder}/${relPath}` : relPath,
        content: file.content ?? "",
      };
    })
    .filter((f): f is { fullPath: string; content: string } => Boolean(f));

  if (normalizedFiles.length === 0) {
    throw new Error("Không có tệp hợp lệ để đẩy lên GitHub.");
  }

  const repoUrl = `https://github.com/${owner}/${repoName}`;
  const submitUrl = cleanFolder
    ? `${repoUrl}/tree/${encodeURIComponent(branch)}/${cleanFolder
        .split("/")
        .map((s) => encodeURIComponent(s))
        .join("/")}`
    : repoUrl;

  // FAST PATH: Atomic single-commit push via GitHub Git Data API (parallel blobs -> tree -> commit -> ref)
  // Cuts 5-file push time from ~5s (5 commits) down to ~1.2s (1 clean commit)!
  try {
    const repoBaseApi = `${GITHUB_API_BASE}/repos/${encodeURIComponent(owner)}/${encodeURIComponent(repoName)}`;
    const authJsonHeaders = {
      ...buildGithubHeaders(token),
      "Content-Type": "application/json",
    };

    const refRes = await fetch(`${repoBaseApi}/git/ref/heads/${encodeURIComponent(branch)}`, {
      headers: buildGithubHeaders(token),
      signal: AbortSignal.timeout(12_000),
    });

    if (refRes.ok) {
      const refData = (await refRes.json()) as Record<string, unknown>;
      const refObj =
        refData.object && typeof refData.object === "object"
          ? (refData.object as Record<string, unknown>)
          : {};
      const headCommitSha = typeof refObj.sha === "string" ? refObj.sha : "";

      if (headCommitSha) {
        const commitRes = await fetch(`${repoBaseApi}/git/commits/${headCommitSha}`, {
          headers: buildGithubHeaders(token),
          signal: AbortSignal.timeout(12_000),
        });
        if (commitRes.ok) {
          const commitData = (await commitRes.json()) as Record<string, unknown>;
          const treeObj =
            commitData.tree && typeof commitData.tree === "object"
              ? (commitData.tree as Record<string, unknown>)
              : {};
          const baseTreeSha = typeof treeObj.sha === "string" ? treeObj.sha : "";

          if (baseTreeSha) {
            // Create all blobs in parallel
            const createdBlobs = await Promise.all(
              normalizedFiles.map(async (f) => {
                const blobRes = await fetch(`${repoBaseApi}/git/blobs`, {
                  method: "POST",
                  headers: authJsonHeaders,
                  body: JSON.stringify({ content: f.content, encoding: "utf-8" }),
                  signal: AbortSignal.timeout(20_000),
                });
                if (!blobRes.ok) {
                  throw new Error(`Blob ${f.fullPath}: ${await parseGithubError(blobRes)}`);
                }
                const blobData = (await blobRes.json()) as Record<string, unknown>;
                return {
                  path: f.fullPath,
                  sha: String(blobData.sha ?? ""),
                };
              })
            );

            const treeRes = await fetch(`${repoBaseApi}/git/trees`, {
              method: "POST",
              headers: authJsonHeaders,
              body: JSON.stringify({
                base_tree: baseTreeSha,
                tree: createdBlobs.map((b) => ({
                  path: b.path,
                  mode: "100644",
                  type: "blob",
                  sha: b.sha,
                })),
              }),
              signal: AbortSignal.timeout(15_000),
            });

            if (treeRes.ok) {
              const newTreeData = (await treeRes.json()) as Record<string, unknown>;
              const newTreeSha = String(newTreeData.sha ?? "");
              const newCommitRes = await fetch(`${repoBaseApi}/git/commits`, {
                method: "POST",
                headers: authJsonHeaders,
                body: JSON.stringify({
                  message: baseMessage,
                  tree: newTreeSha,
                  parents: [headCommitSha],
                }),
                signal: AbortSignal.timeout(15_000),
              });

              if (newCommitRes.ok) {
                const newCommitData = (await newCommitRes.json()) as Record<string, unknown>;
                const newCommitSha = String(newCommitData.sha ?? "");
                const updateRefRes = await fetch(
                  `${repoBaseApi}/git/refs/heads/${encodeURIComponent(branch)}`,
                  {
                    method: "PATCH",
                    headers: authJsonHeaders,
                    body: JSON.stringify({ sha: newCommitSha, force: false }),
                    signal: AbortSignal.timeout(15_000),
                  }
                );

                if (updateRefRes.ok) {
                  return {
                    ok: true,
                    owner,
                    repo: repoName,
                    branch,
                    folderPath: cleanFolder,
                    repoUrl,
                    submitUrl,
                    pushedFiles: createdBlobs.map((b) => ({
                      path: b.path,
                      sha: b.sha,
                      htmlUrl: `${repoUrl}/blob/${encodeURIComponent(branch)}/${encodeRepoPath(b.path)}`,
                    })),
                  };
                }
              }
            }
          }
        }
      }
    }
  } catch {
    // Graceful fallback to Contents API below (e.g. brand-new empty repo without an initial commit)
  }

  // FALLBACK PATH: Contents API (handles completely empty repos safely)
  const pushedFiles: Array<{ path: string; sha: string; htmlUrl: string }> = [];

  for (const file of normalizedFiles) {
    const fullPath = file.fullPath;
    const existingSha = await getExistingFileSha(token, owner, repoName, fullPath, branch);

    const putUrl = `${GITHUB_API_BASE}/repos/${encodeURIComponent(owner)}/${encodeURIComponent(
      repoName
    )}/contents/${encodeRepoPath(fullPath)}`;

    const putBody: Record<string, unknown> = {
      message: baseMessage,
      content: Buffer.from(file.content, "utf8").toString("base64"),
      branch,
    };
    if (existingSha) {
      putBody.sha = existingSha;
    }

    const putRes = await fetch(putUrl, {
      method: "PUT",
      headers: {
        ...buildGithubHeaders(token),
        "Content-Type": "application/json",
      },
      body: JSON.stringify(putBody),
      signal: AbortSignal.timeout(25_000),
    });

    if (!putRes.ok) {
      throw new Error(`Lỗi đẩy tệp ${fullPath}: ${await parseGithubError(putRes)}`);
    }

    const putData = (await putRes.json()) as Record<string, unknown>;
    const contentObj =
      putData.content && typeof putData.content === "object"
        ? (putData.content as Record<string, unknown>)
        : {};
    pushedFiles.push({
      path: fullPath,
      sha: String(contentObj.sha ?? ""),
      htmlUrl: String(contentObj.html_url ?? ""),
    });
  }

  return {
    ok: true,
    owner,
    repo: repoName,
    branch,
    folderPath: cleanFolder,
    repoUrl,
    submitUrl,
    pushedFiles,
  };
}

export function extractGithubStarterUrls(markdown: string): string[] {
  if (!markdown) return [];
  const matches = markdown.match(/https?:\/\/github\.com\/[^\s)>"'`]+/gi) ?? [];
  const unique = new Set<string>();
  for (const m of matches) {
    const clean = m.replace(/[.,;]+$/, "");
    unique.add(clean);
  }
  return Array.from(unique);
}

export async function fetchGithubStarterFiles(
  starterUrl: string,
  rawToken?: string
): Promise<{ url: string; files: GithubFileInput[] }> {
  const m = starterUrl
    .trim()
    .match(/^https?:\/\/github\.com\/([^/]+)\/([^/]+)(?:\/(?:tree|blob)\/([^/]+)(?:\/(.*))?)?$/i);
  if (!m) {
    return { url: starterUrl, files: [] };
  }
  const owner = m[1];
  const repo = m[2].replace(/\.git$/i, "");
  const ref = m[3] || "main";
  const subPath = (m[4] || "").replace(/^\/+|\/+$/g, "");

  const headers = buildGithubHeaders(rawToken);
  const files: GithubFileInput[] = [];

  const crawl = async (currentPath: string, depth: number): Promise<void> => {
    if (depth > 2 || files.length >= 12) return;
    const apiPath = currentPath
      ? `/repos/${encodeURIComponent(owner)}/${encodeURIComponent(repo)}/contents/${encodeRepoPath(
          currentPath
        )}?ref=${encodeURIComponent(ref)}`
      : `/repos/${encodeURIComponent(owner)}/${encodeURIComponent(repo)}/contents?ref=${encodeURIComponent(
          ref
        )}`;
    const res = await fetch(`${GITHUB_API_BASE}${apiPath}`, {
      headers,
      signal: AbortSignal.timeout(12_000),
    });
    if (!res.ok) return;
    const data = await res.json();
    const entries = Array.isArray(data) ? data : [data];

    for (const entry of entries) {
      if (!entry || typeof entry !== "object" || files.length >= 12) continue;
      const e = entry as Record<string, unknown>;
      const type = String(e.type ?? "");
      const pathStr = String(e.path ?? "");
      const size = Number(e.size ?? 0);
      if (type === "dir") {
        await crawl(pathStr, depth + 1);
      } else if (type === "file" && size <= 80_000) {
        const relName = subPath && pathStr.startsWith(`${subPath}/`)
          ? pathStr.slice(subPath.length + 1)
          : String(e.name ?? pathStr);
        let content = "";
        if (typeof e.content === "string" && e.encoding === "base64") {
          content = Buffer.from(e.content.replace(/\n/g, ""), "base64").toString("utf8");
        } else if (typeof e.download_url === "string" && e.download_url) {
          const rawRes = await fetch(e.download_url, {
            headers,
            signal: AbortSignal.timeout(10_000),
          }).catch(() => null);
          if (rawRes?.ok) {
            content = await rawRes.text();
          }
        }
        if (relName) {
          files.push({ path: relName, content });
        }
      }
    }
  };

  await crawl(subPath, 0);
  return { url: starterUrl, files };
}

export async function listGithubFolders(
  rawToken: string,
  params: { owner: string; repo: string; branch?: string }
): Promise<{ branch: string; folders: string[]; truncated: boolean }> {
  const token = cleanGithubToken(rawToken);
  if (!token) throw new Error("Chưa nhập GitHub Token.");
  const owner = params.owner.trim();
  const repo = params.repo.trim();
  if (!owner || !repo) throw new Error("Thiếu owner/repo.");

  const base = `${GITHUB_API_BASE}/repos/${encodeURIComponent(owner)}/${encodeURIComponent(repo)}`;
  let branch = (params.branch || "").trim();
  if (!branch) {
    const rRes = await fetch(base, {
      headers: buildGithubHeaders(token),
      signal: AbortSignal.timeout(12_000),
    });
    if (!rRes.ok) throw new Error(await parseGithubError(rRes));
    const rObj = (await rRes.json()) as Record<string, unknown>;
    branch = typeof rObj.default_branch === "string" ? rObj.default_branch : "main";
  }

  const res = await fetch(`${base}/git/trees/${encodeURIComponent(branch)}?recursive=1`, {
    headers: buildGithubHeaders(token),
    signal: AbortSignal.timeout(20_000),
  });
  if (res.status === 404 || res.status === 409) {
    return { branch, folders: [], truncated: false };
  }
  if (!res.ok) throw new Error(await parseGithubError(res));
  const data = (await res.json()) as Record<string, unknown>;
  const tree = Array.isArray(data.tree) ? data.tree : [];
  const folders = tree
    .filter(
      (e): e is Record<string, unknown> =>
        Boolean(e) && typeof e === "object" && (e as Record<string, unknown>).type === "tree"
    )
    .map((e) => String(e.path ?? ""))
    .filter((p) => p && !p.split("/").some((seg) => seg.startsWith(".")))
    .sort((a, b) => a.localeCompare(b, "vi", { numeric: true }));
  return { branch, folders, truncated: data.truncated === true };
}

const BINARY_EXT_RE =
  /\.(png|jpe?g|gif|webp|ico|bmp|svg|pdf|zip|tar|gz|7z|rar|exe|dll|so|dylib|pyc|pyo|class|jar|woff2?|ttf|eot|mp3|mp4|wav|avi|mov|bin|db|sqlite)$/i;
const SKIP_DIR_RE = /^(?:\.git|node_modules|__pycache__|\.venv|venv|dist|build|\.next|\.idea|\.vscode)$/i;

export async function fetchGithubRepoFolderFiles(
  rawToken: string,
  params: { owner: string; repo: string; branch?: string; folderPath?: string }
): Promise<{ branch: string; folderPath: string; files: GithubFileInput[]; skippedCount: number }> {
  const token = cleanGithubToken(rawToken);
  if (!token) throw new Error("Chưa nhập GitHub Token.");
  const owner = params.owner.trim();
  const repo = params.repo.trim();
  if (!owner || !repo) throw new Error("Thiếu owner/repo.");

  const headers = buildGithubHeaders(token);
  const base = `${GITHUB_API_BASE}/repos/${encodeURIComponent(owner)}/${encodeURIComponent(repo)}`;

  let branch = (params.branch || "").trim();
  if (!branch) {
    const rRes = await fetch(base, { headers, signal: AbortSignal.timeout(12_000) });
    if (!rRes.ok) throw new Error(await parseGithubError(rRes));
    const rObj = (await rRes.json()) as Record<string, unknown>;
    branch = typeof rObj.default_branch === "string" ? rObj.default_branch : "main";
  }

  const cleanFolder = (params.folderPath || "")
    .replace(/\\/g, "/")
    .replace(/^\/+|\/+$/g, "");

  const files: GithubFileInput[] = [];
  let skippedCount = 0;
  const MAX_FILES = 15;
  const MAX_SIZE_BYTES = 65_000;

  const crawl = async (currentPath: string, depth: number): Promise<void> => {
    if (depth > 2 || files.length >= MAX_FILES) return;
    const apiPath = currentPath
      ? `${base}/contents/${encodeRepoPath(currentPath)}?ref=${encodeURIComponent(branch)}`
      : `${base}/contents?ref=${encodeURIComponent(branch)}`;
    const res = await fetch(apiPath, { headers, signal: AbortSignal.timeout(12_000) });
    if (res.status === 404 || res.status === 409) return;
    if (!res.ok) throw new Error(await parseGithubError(res));
    const data = await res.json();
    const entries = Array.isArray(data) ? data : [data];

    const fileEntries: Array<Record<string, unknown>> = [];
    const dirEntries: Array<Record<string, unknown>> = [];

    for (const entry of entries) {
      if (!entry || typeof entry !== "object") continue;
      const e = entry as Record<string, unknown>;
      const type = String(e.type ?? "");
      const name = String(e.name ?? "");
      if (type === "dir") {
        if (!SKIP_DIR_RE.test(name) && !name.startsWith(".")) {
          dirEntries.push(e);
        }
      } else if (type === "file") {
        const size = Number(e.size ?? 0);
        if (BINARY_EXT_RE.test(name) || size > MAX_SIZE_BYTES) {
          skippedCount += 1;
        } else {
          fileEntries.push(e);
        }
      }
    }

    // Fetch text file contents in parallel (respecting MAX_FILES)
    const takeFiles = fileEntries.slice(0, Math.max(0, MAX_FILES - files.length));
    skippedCount += Math.max(0, fileEntries.length - takeFiles.length);

    const loaded = await Promise.all(
      takeFiles.map(async (e): Promise<GithubFileInput | null> => {
        const pathStr = String(e.path ?? "");
        const relPath =
          cleanFolder && pathStr.startsWith(`${cleanFolder}/`)
            ? pathStr.slice(cleanFolder.length + 1)
            : pathStr || String(e.name ?? "");
        if (!relPath) return null;

        let content = "";
        if (typeof e.content === "string" && e.encoding === "base64") {
          content = Buffer.from(e.content.replace(/\n/g, ""), "base64").toString("utf8");
        } else if (typeof e.download_url === "string" && e.download_url) {
          const rawRes = await fetch(e.download_url, {
            headers,
            signal: AbortSignal.timeout(10_000),
          }).catch(() => null);
          if (rawRes?.ok) {
            content = await rawRes.text();
          } else {
            return null;
          }
        }
        return { path: relPath, content };
      })
    );

    for (const item of loaded) {
      if (item) files.push(item);
    }

    // Only recurse into sub-folders if user selected a specific folder (avoid downloading entire giant monorepo at root!)
    if (cleanFolder && files.length < MAX_FILES) {
      for (const d of dirEntries) {
        if (files.length >= MAX_FILES) break;
        const dPath = String(d.path ?? "");
        if (dPath) await crawl(dPath, depth + 1);
      }
    }
  };

  await crawl(cleanFolder, 0);
  return { branch, folderPath: cleanFolder, files, skippedCount };
}
