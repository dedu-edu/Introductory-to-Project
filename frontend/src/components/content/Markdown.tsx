import Link from "next/link";
import type { ComponentProps } from "react";
import ReactMarkdown, { type Components } from "react-markdown";
import remarkGfm from "remark-gfm";

import { splitCallouts } from "@/lib/markdown/callouts";
import { slugify } from "@/lib/markdown/slug";

import { Callout } from "./Callout";
import { CodeBlock } from "./CodeBlock";

type HastNode = { type: string; value?: string; tagName?: string; properties?: Record<string, unknown>; children?: HastNode[] };

function textOf(node: HastNode | undefined): string {
  if (!node) return "";
  if (node.type === "text") return node.value ?? "";
  return (node.children ?? []).map(textOf).join("");
}

function SmartLink({ href = "", children, ...rest }: ComponentProps<"a">) {
  if (href.startsWith("/") || href.startsWith("#")) return <Link href={href}>{children}</Link>;
  return (
    <a href={href} target="_blank" rel="noopener noreferrer" {...rest}>
      {children}
    </a>
  );
}

function heading(Tag: "h2" | "h3") {
  return function Heading({ children }: { children?: React.ReactNode }) {
    const id = slugify(String(Array.isArray(children) ? children.join("") : (children ?? "")));
    return <Tag id={id}>{children}</Tag>;
  };
}

const BLOCK_COMPONENTS: Components = {
  a: SmartLink,
  h2: heading("h2"),
  h3: heading("h3"),
  pre({ node }) {
    const code = (node as HastNode | undefined)?.children?.find((child) => child.tagName === "code");
    const className = (code?.properties?.className as string[] | undefined)?.[0] ?? "";
    return <CodeBlock code={textOf(code)} lang={className.replace("language-", "")} />;
  },
  table: ({ children }) => (
    <div className="table-scroll">
      <table>{children}</table>
    </div>
  ),
};

const INLINE_COMPONENTS: Components = { a: SmartLink, p: ({ children }) => <>{children}</> };

/** Админд бичсэн Markdown-ыг харуулна. inline=true бол <p>-гүйгээр (нэг мөр). */
export function Markdown({ source, inline = false }: { source: string; inline?: boolean }) {
  if (inline) {
    return (
      <ReactMarkdown remarkPlugins={[remarkGfm]} components={INLINE_COMPONENTS}>
        {source}
      </ReactMarkdown>
    );
  }
  return (
    <>
      {splitCallouts(source).map((part, index) =>
        part.type === "callout" ? (
          <Callout key={index} kind={part.kind} title={part.title}>
            <Markdown source={part.text} />
          </Callout>
        ) : (
          <ReactMarkdown key={index} remarkPlugins={[remarkGfm]} components={BLOCK_COMPONENTS}>
            {part.text}
          </ReactMarkdown>
        ),
      )}
    </>
  );
}
