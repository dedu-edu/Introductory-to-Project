"use client";

/** Django API ажиллахгүй үед харагдах хуудас. */
export default function ErrorPage({ reset }: { error: Error; reset: () => void }) {
  return (
    <main id="main" className="home" style={{ padding: "4rem 1rem" }}>
      <h1>Сервертэй холбогдож чадсангүй</h1>
      <p>
        Агуулгын сервер (Django API) түр ажиллахгүй байна. Сервер удаан хугацаанд ашиглагдаагүй бол сэрэхэд нэг
        минут орчим зарцуулдаг — хэсэг хүлээгээд дахин оролдоно уу.
      </p>
      <button type="button" className="icon-button" style={{ width: "auto", padding: "0 1rem" }} onClick={reset}>
        Дахин оролдох
      </button>
    </main>
  );
}
