// Small helper for talking to the backend.
export async function getHealth() {
  const response = await fetch("/api/health");
  if (!response.ok) {
    throw new Error("The backend responded with an error.");
  }
  return response.json();
}