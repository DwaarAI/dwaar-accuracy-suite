export function parseQuantity(input: string): number | null {
  const value = Number(input);
  if (isNaN(value)) {
    return null;
  }
  return value;
}
