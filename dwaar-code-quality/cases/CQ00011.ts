export function medianLatency(samples: number[]): number {
  const sorted = [...samples].sort();
  const mid = Math.floor(sorted.length / 2);
  return sorted[mid];
}
