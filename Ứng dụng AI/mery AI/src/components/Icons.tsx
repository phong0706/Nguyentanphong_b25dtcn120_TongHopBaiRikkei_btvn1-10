import type { SVGProps } from 'react';

type IconProps = SVGProps<SVGSVGElement>;

export function PlayIcon(props: IconProps) {
  return (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true" {...props}>
      <path d="M4.2 2.6L13 8L4.2 13.4V2.6Z" stroke="currentColor" strokeWidth="1.25" strokeLinejoin="miter" />
    </svg>
  );
}

export function PauseIcon(props: IconProps) {
  return (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true" {...props}>
      <path d="M5 3V13M11 3V13" stroke="currentColor" strokeWidth="1.5" strokeLinecap="square" />
    </svg>
  );
}

export function VolumeOnIcon(props: IconProps) {
  return (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true" {...props}>
      <path d="M2.5 6H5.5L9 3V13L5.5 10H2.5V6Z" stroke="currentColor" strokeWidth="1.25" strokeLinejoin="miter" />
      <path d="M11.5 5.5C12.6 6.7 12.6 9.3 11.5 10.5" stroke="currentColor" strokeWidth="1.25" />
      <path d="M13.5 3.8C15.3 6 15.3 10 13.5 12.2" stroke="currentColor" strokeWidth="1.15" />
    </svg>
  );
}

export function VolumeOffIcon(props: IconProps) {
  return (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true" {...props}>
      <path d="M2.5 6H5.5L9 3V13L5.5 10H2.5V6Z" stroke="currentColor" strokeWidth="1.25" />
      <path d="M11.5 5.5L15 10.5M15 5.5L11.5 10.5" stroke="currentColor" strokeWidth="1.25" />
    </svg>
  );
}

export function Cube3DIcon(props: IconProps) {
  return (
    <svg width="15" height="15" viewBox="0 0 16 16" fill="none" aria-hidden="true" {...props}>
      <path d="M8 1.5L14 4.8V11.2L8 14.5L2 11.2V4.8L8 1.5Z" stroke="currentColor" strokeWidth="1.2" />
      <path d="M8 8V14.5M8 8L14 4.8M8 8L2 4.8" stroke="currentColor" strokeWidth="1.1" />
    </svg>
  );
}

export function SlidersIcon(props: IconProps) {
  return (
    <svg width="15" height="15" viewBox="0 0 16 16" fill="none" aria-hidden="true" {...props}>
      <path d="M2 4H14M2 8H14M2 12H14" stroke="currentColor" strokeWidth="1.15" />
      <rect x="4.5" y="2.5" width="2.4" height="3" fill="currentColor" />
      <rect x="9.5" y="6.5" width="2.4" height="3" fill="currentColor" />
      <rect x="6" y="10.5" width="2.4" height="3" fill="currentColor" />
    </svg>
  );
}

export function ArrowDownIcon(props: IconProps) {
  return (
    <svg width="15" height="15" viewBox="0 0 16 16" fill="none" aria-hidden="true" {...props}>
      <path d="M8 2.5V13.5M4 9.5L8 13.5L12 9.5" stroke="currentColor" strokeWidth="1.25" />
    </svg>
  );
}

export function SkipIcon(props: IconProps) {
  return (
    <svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true" {...props}>
      <path d="M3 3.5L9.5 8L3 12.5V3.5Z" stroke="currentColor" strokeWidth="1.2" />
      <path d="M12.5 3.5V12.5" stroke="currentColor" strokeWidth="1.4" />
    </svg>
  );
}

export function BellIcon(props: IconProps) {
  return (
    <svg width="15" height="15" viewBox="0 0 16 16" fill="none" aria-hidden="true" {...props}>
      <path
        d="M8 2C5.5 2 4 4 4 6.8V10L2.5 11.8H13.5L12 10V6.8C12 4 10.5 2 8 2Z"
        stroke="currentColor"
        strokeWidth="1.2"
      />
      <path d="M6.4 12.2C6.8 13.4 9.2 13.4 9.6 12.2" stroke="currentColor" strokeWidth="1.2" />
    </svg>
  );
}

export function RotateResetIcon(props: IconProps) {
  return (
    <svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true" {...props}>
      <path d="M13 8A5 5 0 1 1 11.4 4.3" stroke="currentColor" strokeWidth="1.25" />
      <path d="M11.6 1.8V4.6H8.8" stroke="currentColor" strokeWidth="1.25" />
    </svg>
  );
}
