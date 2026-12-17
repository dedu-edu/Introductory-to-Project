/**
 * Хуудас зурагдахаас өмнө гэрэл / харанхуй горимыг тохируулна (анивчихгүй).
 * Сонголтыг зөвхөн хөтчийн localStorage-д хадгална — cookie үгүй (NFR-03).
 */
const SCRIPT = `try{var t=localStorage.getItem("theme");if(t==="light"||t==="dark")document.documentElement.dataset.theme=t}catch(e){}`;

export function ThemeScript() {
  return <script dangerouslySetInnerHTML={{ __html: SCRIPT }} />;
}
