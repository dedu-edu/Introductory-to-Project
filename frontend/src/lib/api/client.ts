import "server-only";

const API_URL = (process.env.DJANGO_API_URL ?? "http://127.0.0.1:8000").replace(/\/$/, "");
// Render-ийн үнэгүй сервер унтаж байвал сэрэхэд ~1 минут зарцуулна.
const TIMEOUT_MS = 90_000;

export class ApiError extends Error {
  constructor(
    message: string,
    public status: number,
  ) {
    super(message);
  }
}

/**
 * Django API-аас JSON авна (зөвхөн сервер талд). 404 бол null буцаана.
 * Админд засвар хиймэгц харагдахын тулд кэшлэхгүй.
 */
export async function apiGet<T>(path: string): Promise<T | null> {
  let response: Response;
  try {
    response = await fetch(`${API_URL}/api/${path}`, {
      cache: "no-store",
      headers: { Accept: "application/json" },
      signal: AbortSignal.timeout(TIMEOUT_MS),
    });
  } catch {
    throw new ApiError("Django API-тай холбогдож чадсангүй.", 503);
  }
  if (response.status === 404) return null;
  if (!response.ok) throw new ApiError(`API алдаа: ${response.status}`, response.status);
  return (await response.json()) as T;
}
