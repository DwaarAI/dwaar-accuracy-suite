export function pageSize(isMobile: boolean): number {
  if (isMobile) {
    return 20;
  } else {
    return 50;
  }
}
