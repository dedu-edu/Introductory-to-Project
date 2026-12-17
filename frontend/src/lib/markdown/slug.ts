/** Кирилл гарчгаас уншигдах anchor үүсгэнэ: "Элемент нэмэх" → "элемент-нэмэх". */
export function slugify(text: string): string {
  return text
    .toLowerCase()
    .trim()
    .replace(/[^\p{L}\p{N}\s_-]/gu, "")
    .replace(/[\s_]+/g, "-")
    .replace(/-+/g, "-");
}
