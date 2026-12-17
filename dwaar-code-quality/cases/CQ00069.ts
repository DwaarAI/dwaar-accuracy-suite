export function parseQuantity(input: string): number | null {
  const value = Number(input);
  if (Number.isNaN(value)) {
    return null;
  }
  return value;
}
