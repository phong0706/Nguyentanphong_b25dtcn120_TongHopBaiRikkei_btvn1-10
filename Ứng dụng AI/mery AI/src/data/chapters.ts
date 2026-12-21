export interface ArchivalNote {
  year: string;
  heading: string;
  detail: string;
}

export interface TimelineEntry {
  date: string;
  location: string;
  event: string;
}

export interface ChapterData {
  id: string;
  roman: string;
  index: number;
  titleVi: string;
  subtitleLatin: string;
  epochTag: string;
  leadParagraph: string;
  paragraphs: string[];
  pullQuote: {
    text: string;
    attribution: string;
  };
  marginalia: ArchivalNote[];
  timeline: TimelineEntry[];
  plate: {
    plateNumber: string;
    resolutionTag: string;
    titleVi: string;
    captionVi: string;
    cameraNote: string;
    imageSrc: string;
    altVi: string;
    materialKeys: string[];
  };
  musicalCue: {
    label: string;
    noteVi: string;
  };
}

export const CHAPTERS: ChapterData[] = [
  {
    id: 'khoi-nguyen-thanh-gia',
    roman: 'I',
    index: 0,
    titleVi: 'Khởi nguyên & Thánh giá',
    subtitleLatin: 'Origines et Crux · Lux in Tenebris',
    epochTag: '274 – 354 CN · RÔMA & ĐÔNG CHÍ',
    leadParagraph:
      'Trước khi mùa lễ khoác lên mình ánh đèn rực rỡ khắp các quảng trường châu Âu, đêm 25 tháng 12 ra đời giữa khoảng lặng băng giá của tiết Đông chí — thời khắc bóng đêm đạt cực điểm và con người cổ đại ngước nhìn đường chân trời đón tia ánh sáng đầu tiên trở lại.',
    paragraphs: [
      'Tại Đế quốc La Mã, hạ tuần tháng Chạp từ lâu đã rộn ràng với lễ hội Saturnalia tôn vinh thần nông Saturn và ngày Dies Natalis Solis Invicti — lễ Sinh nhật Mặt trời Bất khả chiến bại do Hoàng đế Aurelianus thiết lập năm 274. Nhưng lịch sử học hiện đại chỉ ra rằng việc cộng đồng Kitô giáo sơ khai ấn định ngày 25 tháng 12 còn bắt nguồn từ “học thuyết tính toán tuần hoàn”: theo quan niệm cổ đại, nếu biến cố Thập giá diễn ra vào ngày 25 tháng 3 theo lịch Rôma, thì chín tháng sau — ngày 25 tháng 12 — chính là đêm Nhập thể.',
      'Chứng tích văn bản xưa nhất còn lưu giữ đến hôm nay nằm trong Niên biểu năm 354 (Chronographus anni 354) do thư pháp gia Furius Dionysius Filocalus biên soạn tại Rôma. Dòng ghi vắn tắt chép: “VIII kal. Ian. natus Christus in Betleem Iudeae” — ngày 25 tháng 12, Đức Kitô giáng sinh tại Bêlem miền Giuđêa, phản ánh một phụng vụ đã bén rễ tại Rôma ít nhất từ năm 336.',
      'Trong mỹ học phụng vụ cổ điển, biểu tượng Thánh giá chưa từng tách rời khỏi đêm Giáng sinh. Được chạm từ thớ gỗ óc chó sẫm, nạm đồng thau cổ và cắm vững trên bệ đá vôi giáo đường bên hai ngọn nến sáp ong ấm áp, Thánh giá là trục đứng neo giữ ánh sáng và lòng trắc ẩn giữa đêm đông.',
    ],
    pullQuote: {
      text: 'Ánh sáng chiếu soi trong bóng tối, và bóng tối đã không diệt được ánh sáng.',
      attribution: 'Phúc âm Gioan 1:5 · Đọc trong Thánh lễ Rạng đông mùa Giáng sinh',
    },
    marginalia: [
      {
        year: '354 CN',
        heading: 'Niên biểu Filocalus',
        detail:
          'Bản thảo cổ tại Rôma ghi nhận lần đầu tiên lễ Giáng sinh ngày 25/12 cùng danh mục các giám mục thành Rôma.',
      },
      {
        year: '25 THÁNG 3',
        heading: 'Trục Xuân phân – Đông chí',
        detail:
          'Thần học cổ điển nối liền ngày Truyền tin (25/3) với đêm Giáng sinh (25/12) qua biểu tượng ánh sáng vượt qua đêm trường.',
      },
    ],
    timeline: [
      {
        date: '274 CN',
        location: 'Rôma',
        event: 'Hoàng đế Aurelianus cung hiến đền thờ Sol Invictus vào tiết Đông chí ngày 25/12.',
      },
      {
        date: '336 CN',
        location: 'Rôma',
        event: 'Cộng đồng Kitô hữu cử hành phụng vụ Giáng sinh đầu tiên được ghi chép trong nguồn cổ.',
      },
      {
        date: '354 CN',
        location: 'Niên biểu Filocalus',
        event: 'Văn kiện lịch sử xác thực sớm nhất ghi rõ ngày 25 tháng 12 là lễ sinh nhật tại Bêlem.',
      },
    ],
    plate: {
      plateNumber: 'BẢN HỌA I · THÁNH GIÁ ÁNH SÁNG',
      resolutionTag: 'STUDIO 3D RENDER · ULTRA HD',
      titleVi: 'Thánh giá Gỗ óc chó, Đồng thau cổ & Nến sáp ong',
      captionVi:
        'Bệ đá vôi giáo đường ba bậc nâng đỡ thân gỗ óc chó vát cạnh khảm hoa văn đồng thau cổ, tỏa ánh ấm bên hai ngọn nến sáp ong nguyên chất.',
      cameraNote: '85mm Chiaroscuro Studio · 3D Parallax Depth Frame',
      imageSrc: '/media/plate-cross-4k.jpg',
      altVi: 'Tác phẩm điêu khắc 3D Thánh giá gỗ óc chó khảm đồng thau cổ trên bệ đá vôi cùng hai ngọn nến sáp ong cháy sáng.',
      materialKeys: ['walnut', 'brass', 'limestone', 'beeswax'],
    },
    musicalCue: {
      label: 'Tổ khúc I · Tĩnh lặng Đông chí',
      noteVi: 'Bè Soprano và tiếng chuông trầm mở đầu mô-típ bốn nốt như ánh nến lẻ loi trên đá lạnh.',
    },
  },
  {
    id: 'cay-thong-mua-dong',
    roman: 'II',
    index: 1,
    titleVi: 'Cây thông mùa đông',
    subtitleLatin: 'Arbor Hiemalis · Lignum Vitae',
    epochTag: 'THẾ KỶ XV – XVII · BALTIC & STRASBOURG',
    leadParagraph:
      'Khi rừng sồi và bạch dương châu Âu trút sạch lá trước gió tuyết, chỉ còn họ tùng bách giữ nguyên sắc lục thẫm trên từng tán kim phủ sương. Từ tín ngưỡng cổ đại về sức sống bất diệt đến những ngọn nến sáp ong gắn trên cành vân sam xứ Alsace, cây thông mùa đông là bài ca hình học của thiên nhiên giữa băng giá.',
    paragraphs: [
      'Từ thời La Mã và Bắc Âu tiền Kitô giáo, việc mang cành thường xanh — vân sam, linh sam, nhựa ruồi và tầm gửi — vào ngưỡng cửa trong tuần lễ Đông chí mang ý nghĩa như lời giao ước rằng mùa xuân vẫn đang ngủ yên trong nhựa cây. Cấu trúc tán hình nón phân tầng của loài vân sam trắng (Abies alba) giúp tuyết nặng trượt xuống mà không gãy thân.',
      'Trong đêm tối thời Trung cổ, cây xanh bước vào sân nhà thờ qua vở “Kịch Vườn Địa đàng” (Paradeisspiel) diễn ngày 24 tháng 12, dựng một cây linh sam gọi là Paradeisbaum treo táo đỏ và bánh lễ trắng — tiền thân trực tiếp của quả châu và ngôi sao vàng trên đỉnh thông.',
      'Biên niên sử hội phường tại Tallinn (1441) và Riga (1510) ghi nhận cây thông mùa đông giữa quảng trường, còn bản thảo tại Strasbourg năm 1605 đã mô tả rành mạch những cây linh sam trong nhà dân được thắp sáng bằng những chiếc kẹp đồng thau nâng đỡ nến sáp ong nguyên chất.',
    ],
    pullQuote: {
      text: 'Họ dựng những cây linh sam trong gian phòng tại Strasbourg, treo lên đó hoa hồng giấy màu, táo đỏ, bánh lễ và vàng lá mỏng.',
      attribution: 'Biên niên sử Strasbourg (1605) · Tư liệu sớm nhất về cây thông Giáng sinh trong gia đình',
    },
    marginalia: [
      {
        year: '24 THÁNG 12',
        heading: 'Paradeisbaum',
        detail:
          'Vở kịch Trung cổ về Ađam và Eva dùng cây linh sam treo táo và bánh lễ trắng — tiền thân của cây thông Giáng sinh.',
      },
      {
        year: 'ABIES ALBA',
        heading: 'Giải phẫu lá kim',
        detail:
          'Tán cây xoắn ốc đón ánh sáng yếu ớt mùa đông, tỏa hương tinh dầu thông dịu nhẹ khi gặp hơi ấm nến sáp ong.',
      },
    ],
    timeline: [
      {
        date: '1441 & 1510',
        location: 'Tallinn & Riga',
        event: 'Hội Huynh đệ Đầu Đen dựng cây thường xanh nghi lễ giữa quảng trường tuyết mùa đông.',
      },
      {
        date: '1605',
        location: 'Strasbourg, Alsace',
        event: 'Bản thảo lịch sử đầu tiên miêu tả chi tiết cây linh sam Giáng sinh đặt trong tư gia.',
      },
      {
        date: '1848',
        location: 'Lâu đài Windsor, Anh',
        event: 'Bức khắc gỗ Nữ hoàng Victoria và Hoàng thân Albert bên cây thông thắp nến lan truyền khắp phương Tây.',
      },
    ],
    plate: {
      plateNumber: 'BẢN HỌA II · CÂY THÔNG MÙA ĐÔNG',
      resolutionTag: 'STUDIO 3D RENDER · ULTRA HD',
      titleVi: 'Cây vân sam Alsace phủ sương & Nến kẹp đồng thau',
      captionVi:
        'Tán vân sam xanh thẫm phủ sương muối trên bệ gỗ óc chó tiện tay và vòng đá vôi cổ, thắp sáng bởi nến sáp ong kẹp đồng thau cùng ngôi sao bát giác.',
      cameraNote: '85mm Botanical Studio · Subsurface Beeswax Glow',
      imageSrc: '/media/plate-pine-4k.jpg',
      altVi: 'Tác phẩm 3D cây thông vân sam phủ sương với những cây nến sáp ong kẹp đồng thau cháy sáng và ngôi sao đồng trên đỉnh.',
      materialKeys: ['winterPine', 'walnut', 'brass', 'beeswax'],
    },
    musicalCue: {
      label: 'Tổ khúc II · Gió qua tán vân sam',
      noteVi: 'Bè Alto đan xen vào đường giai điệu chính như những tầng lá kim chồng lớp trong sương lạnh.',
    },
  },
  {
    id: 'tuan-loc-phuong-bac',
    roman: 'III',
    index: 2,
    titleVi: 'Tuần lộc phương Bắc',
    subtitleLatin: 'Rangifer Tarandus · Borealis',
    epochTag: 'VÒNG CỰC BẮC & THI CA 1821 – 1823',
    leadParagraph:
      'Trước khi mang những cái tên ngân vang trong bài thơ đêm Giáng sinh New York thế kỷ XIX, tuần lộc phương Bắc đã đồng hành hàng thiên niên kỷ cùng các bộ tộc mục du Sámi và Siberia qua những hành trình di cư hàng nghìn dặm dưới bầu trời cực quang.',
    paragraphs: [
      'Với người Sámi vùng Sápmi và người Nenets tại đài nguyên Siberia, Rangifer tarandus là sinh mệnh sống còn của cả nền văn minh băng giá: đôi móng rộng tự co giãn theo mùa để bới địa y dưới tuyết dày, còn những sợi gân ở khớp chân phát ra tiếng “tách” khẽ đều đặn giúp cả đàn giữ nhịp giữa cơn bão tuyết.',
      'Một chi tiết sinh học kỳ thú: tuần lộc là loài duy nhất trong họ hươu nai mà cả con đực lẫn con cái đều mọc gạc. Nhưng vào cuối thu sau mùa giao phối, tuần lộc đực rụng hết bộ gạc đồ sộ; chỉ có những con tuần lộc cái mới giữ trọn vương miện gạc uy nghi suốt tháng Chạp — nên đoàn tuần lộc vượt màn sương đêm 24 tháng 12 mang dáng dấp bền bỉ của những con tuần lộc cái vùng cực.',
      'Năm 1821 tại New York, sách tranh “Old Santeclaus with Much Delight” lần đầu vẽ một chú tuần lộc kéo xe trượt tuyết; hai năm sau, bài thơ bất hủ năm 1823 “A Visit from St. Nicholas” đã biến loài thú chịu lạnh vùng cực thành đoàn tám chú tuần lộc lướt nhẹ qua tầng sương đêm.',
    ],
    pullQuote: {
      text: 'Giữa vùng đài nguyên im ắng, tiếng gân móng tuần lộc khẽ chạm nhịp như chuỗi tràng hạt gỗ dẫn đàn đi qua đêm trắng.',
      attribution: 'Ghi chép dân tộc học vùng Sápmi · Về tập tính di cư của Rangifer tarandus',
    },
    marginalia: [
      {
        year: 'SINH HỌC VÒNG CỰC',
        heading: 'Vương miện gạc mùa đông',
        detail:
          'Mắt tuần lộc Bắc Cực đổi sắc màng phản xạ từ vàng sang xanh thẫm vào mùa đông để hấp thụ ánh sáng cực quang.',
      },
      {
        year: '1821 → 1823',
        heading: 'Từ một đến tám chú tuần lộc',
        detail:
          'Hình ảnh tuần lộc kéo xe xuất hiện năm 1821 ở New York trước khi trở thành đoàn 8 chú tuần lộc huyền thoại năm 1823.',
      },
    ],
    timeline: [
      {
        date: 'Thiên niên kỷ II TCN',
        location: 'Sápmi & Siberia',
        event: 'Người bản địa Bắc Âu và Tây Bắc Á thuần hóa tuần lộc kéo xe trượt gỗ xuyên mùa đông.',
      },
      {
        date: '1821',
        location: 'New York',
        event: 'Ấn phẩm “The Children’s Friend” minh họa lần đầu tiên hình tượng một chú tuần lộc kéo xe trượt của Santeclaus.',
      },
      {
        date: '23/12/1823',
        location: 'Troy Sentinel, New York',
        event: 'Bài thơ “A Visit from St. Nicholas” ra đời, khắc họa đoàn tám chú tuần lộc băng qua bầu trời đêm đông.',
      },
    ],
    plate: {
      plateNumber: 'BẢN HỌA III · TUẦN LỘC PHƯƠNG BẮC',
      resolutionTag: 'STUDIO 3D RENDER · ULTRA HD',
      titleVi: 'Tuần lộc Gỗ óc chó chạm khắc & Gạc đồng thau',
      captionVi:
        'Hình khối tuần lộc bước sải điêu khắc bằng gỗ óc chó sẫm, tấm yên dạ len đỏ nhựa ruồi và bộ gạc nhánh đồng thau cổ trên phiến đá vôi phủ sương.',
      cameraNote: '85mm Side-Three-Quarter · Arctic Slate Chiaroscuro',
      imageSrc: '/media/plate-reindeer-4k.jpg',
      altVi: 'Tác phẩm 3D chú tuần lộc phương Bắc bằng gỗ óc chó tối màu, bộ gạc đồng thau cổ và tấm yên dạ len đỏ trên phiến đá phủ sương.',
      materialKeys: ['walnut', 'brass', 'woolFelt', 'limestone'],
    },
    musicalCue: {
      label: 'Tổ khúc III · Bước sải qua tầng sương',
      noteVi: 'Bè Bass bước xuống bốn bậc cung Sol thứ trầm hùng như nhịp móng trên tuyết lạnh phương Bắc.',
    },
  },
  {
    id: 'giam-muc-myra-den-ong-gia-noel',
    roman: 'IV',
    index: 3,
    titleVi: 'Từ Giám mục Myra đến Ông già Noel',
    subtitleLatin: 'Sanctus Nicolaus · Sinterklaas · Santa Claus',
    epochTag: '270 – 343 CN · MYRA → HÀ LAN → THẾ KỶ XIX',
    leadParagraph:
      'Ẩn sau chiếc áo khoác nhung đỏ viền lông tuyết và nụ cười rạng rỡ của Ông già Noel là một nhân vật lịch sử bằng xương bằng thịt miền nắng gió Địa Trung Hải: vị Giám mục thành Myra thế kỷ IV, người chọn bóng đêm để trao tặng lòng hào phóng mà không để lại danh tính.',
    paragraphs: [
      'Nikolaos sinh khoảng năm 270 tại Patara và trở thành Giám mục thành Myra thuộc vùng Lycia (nay là Demre, Thổ Nhĩ Kỳ). Giai thoại cổ xưa nổi tiếng nhất kể rằng ông lặng lẽ đi trong đêm tối, ném ba túi vàng qua khung cửa sổ nhà người cha nghèo để cứu ba cô con gái khỏi cảnh bán thân — đồng vàng rơi đúng vào đôi tất phơi bên lò sưởi, khai sinh nghi thức trao quà ẩn danh.',
      'Sau năm 1087, lòng sùng kính Thánh Nikolaos lan khắp châu Âu, đặc biệt đậm nét tại Hà Lan dưới tên gọi Sinterklaas (lễ 5–6 tháng 12). Khi người Hà Lan lập thuộc địa Tân Amsterdam (New York) vào thế kỷ XVII, ký ức về Sinterklaas theo họ lên bờ và dần chuyển âm thành “Santa Claus”.',
      'Thế kỷ XIX và đầu thế kỷ XX chứng kiến cuộc hóa thân nghệ thuật rực rỡ qua văn chương Washington Irving (1809), tranh khắc Thomas Nast (1863–1881) và những bức minh họa màu kinh điển như tác phẩm năm 1903 “When We All Believe” của Rose O’Neill — đưa Ông già Noel trở thành hiện thân bất tử của niềm vui tuổi thơ đêm Giáng sinh.',
    ],
    pullQuote: {
      text: 'Lòng nhân ái trọn vẹn nhất là thứ ánh sáng được đặt lặng lẽ bên khung cửa sổ trong đêm, trước khi kịp có lời cảm tạ.',
      attribution: 'Truyền tích Thánh Nikolaos thành Myra · Giai thoại ba túi vàng thế kỷ IV',
    },
    marginalia: [
      {
        year: 'MYRA · LYCIA',
        heading: 'Lịch sử & Huyền thoại',
        detail:
          'Thánh Nikolaos (k. 270–343 CN) sống bên bờ Địa Trung Hải ấm áp; hình tượng áo tuyết đỏ-trắng hình thành sau hơn 1.500 năm giao thoa văn hóa.',
      },
      {
        year: '1665 – 1668 · AMSTERDAM',
        heading: 'Kiệt tác Jan Steen',
        detail:
          'Bức sơn dầu “Het Sint-Nicolaasfeest” (Rijksmuseum SK-A-385) khắc họa sinh động đêm lễ Thánh Nicholas ấm áp bên bếp lửa gia đình Hà Lan thế kỷ XVII.',
      },
    ],
    timeline: [
      {
        date: 'k. 270 – 343 CN',
        location: 'Patara & Myra (Thổ Nhĩ Kỳ)',
        event: 'Cuộc đời Giám mục Nikolaos — biểu tượng của lòng bác ái ẩn danh và tinh thần bảo trợ trẻ nhỏ.',
      },
      {
        date: '1087',
        location: 'Bari, Ý → Châu Âu',
        event: 'Thánh tích được rước về Bari, khơi dậy truyền thống mừng lễ Thánh Nicholas (6/12) và tập tục tặng quà.',
      },
      {
        date: '1863 – 1903',
        location: 'New York, Hoa Kỳ',
        event: 'Tranh khắc Thomas Nast và tranh minh họa màu Rose O’Neill hoàn thiện chân dung Ông già Noel hiện đại.',
      },
    ],
    plate: {
      plateNumber: 'BẢN HỌA IV · ĐÊM LỄ SINTERKLAAS HÀ LAN',
      resolutionTag: 'RIJKSMUSEUM · SK-A-385 MASTER',
      titleVi: 'Jan Steen — “Het Sint-Nicolaasfeest” (1665–1668)',
      captionVi:
        'Kiệt tác sơn dầu Thời kỳ Hoàng kim Hà Lan (Rijksmuseum Amsterdam) mô tả khoảnh khắc trẻ nhỏ rạng rỡ mở quà đặt trong giày bên ánh nến và bếp lửa đêm lễ Thánh Nicholas — nhịp cầu lịch sử nối Giám mục Myra với Ông già Noel hiện đại.',
      cameraNote: 'Rijksmuseum Amsterdam Public Domain · Dutch Golden Age Chiaroscuro',
      imageSrc: '/media/plate-nicholas-4k.jpg',
      altVi: 'Tranh sơn dầu Het Sint-Nicolaasfeest của Jan Steen (1665–1668) vẽ một gia đình Hà Lan quây quần bên trẻ nhỏ nhận quà trong đêm lễ Thánh Nicholas.',
      materialKeys: ['woolFelt', 'brass', 'beeswax', 'walnut'],
    },
    musicalCue: {
      label: 'Tổ khúc IV · Ngọn đèn qua đêm tuyết',
      noteVi: 'Bè Tenor và Bass đối đáp ấm áp như tiếng bước chân mang quà giữa mùa đông.',
    },
  },
  {
    id: 'thanh-am-va-nghi-le',
    roman: 'V',
    index: 4,
    titleVi: 'Thanh âm & Nghi lễ',
    subtitleLatin: 'Campanae et Cantus · Shchedryk (1916)',
    epochTag: '1901 – 1936 · UKRAINA → CARNEGIE HALL',
    leadParagraph:
      'Ít ai ngờ rằng giai điệu Giáng sinh ám ảnh bậc nhất thế giới — “Carol of the Bells” — vốn không khởi sinh từ tiếng chuông nhà thờ phương Tây, mà từ một câu hát dân gian chúc mùa xuân cổ xưa của người Ukraina mang tên Shchedryk.',
    paragraphs: [
      'Trong tiếng Ukraina, Shchedryk (Щедрик) gắn với đêm Shchedryi Vechir (Đêm Hào phóng), kể câu chuyện một cánh chim én bay đến bên mái hiên báo mùa màng no đủ. Xương sống của dân ca cổ ấy chỉ gồm đúng bốn âm thanh xoay tròn trong phạm vi quãng ba thứ — một mô-típ lặp bất tận (ostinato): Si♭ – La – Si♭ – Sol.',
      'Từ năm 1901 đến năm 1919, nhà soạn nhạc Mykola Leontovych đã mài giũa năm phiên bản khác nhau của khúc dân ca vỏn vẹn bốn nốt ấy, biến nó thành kiệt tác hợp xướng bốn bè (Soprano, Alto, Tenor, Bass) đầy phép màu đối âm (counterpoint) vang vọng hệt như vòm đá giáo đường.',
      'Tháng 10 năm 1922, Dàn hợp xướng Quốc gia Ukraina mang Shchedryk lên sân khấu Carnegie Hall (New York). Đến năm 1936, nhạc trưởng Peter J. Wilhousky cảm nhận giai điệu ngân vang như dàn chuông bạc nhà thờ nên biên soạn lời tiếng Anh “Carol of the Bells”, khai sinh khúc hợp xướng bất hủ của đêm Giáng sinh.',
    ],
    pullQuote: {
      text: 'Chỉ từ bốn nốt nhạc dân gian bé nhỏ quay tròn, Mykola Leontovych đã đúc nên cả một tháp chuông bằng giọng người.',
      attribution: 'Khảo luận âm nhạc học về kỹ thuật đối âm Ostinato trong Shchedryk (1916–1919)',
    },
    marginalia: [
      {
        year: '1916 · KYIV',
        heading: 'Buổi công diễn đầu tiên',
        detail:
          'Sinh viên Đại học Kyiv lần đầu trình diễn kiệt tác Shchedryk của Leontovych vào mùa đông năm 1916.',
      },
      {
        year: 'B♭ – A – B♭ – G',
        heading: 'Tế bào Ostinato 3/4',
        detail:
          'Nhịp 3/4 gồm đen – móc đơn – móc đơn – đen tạo chuyển động quay liên tục như con lắc chuông đồng giáo đường.',
      },
    ],
    timeline: [
      {
        date: '1901 – 1919',
        location: 'Podillia & Kyiv, Ukraina',
        event: 'Mykola Leontovych hoàn thiện năm bản thảo hợp xướng bốn bè cho Shchedryk từ dân ca tiền Kitô giáo.',
      },
      {
        date: '05/10/1922',
        location: 'Carnegie Hall, New York',
        event: 'Dàn hợp xướng Cộng hòa Ukraina công diễn Shchedryk tại Hoa Kỳ, tạo tiếng vang quốc tế.',
      },
      {
        date: '1936',
        location: 'New York',
        event: 'Peter J. Wilhousky viết lời tiếng Anh “Carol of the Bells”, đưa giai điệu vào kinh điển mùa Giáng sinh.',
      },
    ],
    plate: {
      plateNumber: 'BẢN HỌA V · ĐẠI PHONG CẦM THÁNH ĐƯỜNG',
      resolutionTag: '7.7K MASTER · ALBI CATHEDRAL',
      titleVi: 'Đại phong cầm Thánh đường Sainte-Cécile d’Albi (1736)',
      captionVi:
        'Công trình đại phong cầm Baroque vĩ đại bằng gỗ sồi chạm khắc và ống đồng mạ vàng tại Thánh đường Albi — không gian cộng hưởng hoàn mỹ cho bốn bè hợp xướng Shchedryk ngân vang hàng giây giữa đêm đông.',
      cameraNote: 'Cathédrale Sainte-Cécile d’Albi · Gothic Acoustic Sanctuary',
      imageSrc: '/media/cathedral-organ-4k.jpg',
      altVi: 'Đại phong cầm cổ điển bằng gỗ chạm khắc và hàng trăm ống đồng vàng vươn cao dưới vòm mái Thánh đường Sainte-Cécile d’Albi.',
      materialKeys: ['brass', 'walnut', 'limestone', 'beeswax'],
    },
    musicalCue: {
      label: 'Tổ khúc V · Chuông đêm Shchedryk',
      noteVi: 'Tách riêng từng bè Soprano, Alto, Tenor, Bass hoặc Chuông đồng ngay bên dưới hoặc trên Sân khấu Hợp xướng 3D.',
    },
  },
];
