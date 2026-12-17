import type { Metadata } from "next";

import { Breadcrumbs } from "@/components/content/Breadcrumbs";
import { DocsLayout } from "@/components/layout/DocsLayout";
import { SITE } from "@/lib/site";

export const metadata: Metadata = { title: "Сайтын тухай" };

const FACTS: [string, string][] = [
  ["Хувилбар", "v2.0.0"],
  ["Хамрах хүрээ", "Суурь 12 сэдэв: тоо, нөхцөл, давталт, str, list, dict, set ба tuple, функц, хүснэгт, алдаа, файл ба JSON, тест"],
  ["Шалгасан Python", "3.13–3.15"],
  ["Технологи", "Next.js (React, TypeScript) · Django REST API · PostgreSQL"],
  ["Зохиогч", "Г.Хосбаяр"],
  ["Удирдагч багш", "Ц.Түвшинтөгс"],
  ["Лиценз", "Агуулга — CC BY 4.0, код — MIT"],
];

export default function AboutPage() {
  return (
    <DocsLayout>
      <Breadcrumbs items={[{ label: "Нүүр", href: "/" }, { label: "Сайтын тухай" }]} />
      <h1>Сайтын тухай</h1>
      <p className="lead">
        <strong>{SITE.name}</strong> нь Python сурч буй Монгол оюутан, өөрөө суралцагчдад зориулсан, Python-ийн хамгийн
        их хэрэглэгддэг хэсгийг Монгол хэлээр тайлбарласан вэб сайт юм. «Төслийн туршилт» хичээлийн V.TK117 төсөл.
      </p>
      <div className="table-scroll">
        <table>
          <tbody>
            {FACTS.map(([label, value]) => (
              <tr key={label}>
                <th scope="row">{label}</th>
                <td>{value}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <h2>Агуулгын чанар</h2>
      <ul>
        <li>Жишээ код бүрийг серверт автоматаар ажиллуулж, гаралтыг нь шалгадаг.</li>
        <li>Method бүр Синтакс, Тайлбар, Жишээтэй эсэхийг шалгадаг; жишээгүй method-ийг админ хадгалахгүй.</li>
        <li>Нэр томьёог нэгдсэн толийн дагуу хэрэглэнэ.</li>
      </ul>
      <h2>Нууцлал</h2>
      <p>
        Энэ сайт хувийн мэдээлэл, cookie, аналитик цуглуулахгүй, гуравдагч талын скрипт ачаалахгүй. Гэрэл / харанхуй
        горимын сонголт зөвхөн таны хөтөчид хадгалагдана.
      </p>
      <h2>Алдаа мэдээлэх</h2>
      <p>
        Хуудас бүрийн доод хэсгийн <strong>«Алдаа мэдээлэх»</strong> хэсгээр бичнэ — бүртгэл шаардлагагүй. Эсвэл{" "}
        <a href={`mailto:${SITE.contactEmail}`}>{SITE.contactEmail}</a> хаягаар илгээнэ үү.
      </p>
    </DocsLayout>
  );
}
