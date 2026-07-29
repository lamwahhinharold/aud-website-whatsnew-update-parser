from pathlib import Path
from datetime import datetime

import templates as t


def format_display_date(date_str):
    return datetime.strptime(date_str, "%Y%m%d").strftime("%d/%m/%Y")


def flush_text_block(text_paragraphs):
    if not text_paragraphs:
        return None

    joined_text = "<br /><br />".join(text_paragraphs)
    return t.TEXT_BLOCK_TEMPLATE.format(text=joined_text)

def main():
    print("=== AUD Website What's New Update Parser (Traditional Chinese) ===\n")

    date_str = input("Enter the date (YYYYMMDD): ").strip()
    title_str = input("Enter the title: ").strip()
    date_display = format_display_date(date_str)
    home_href = f"../new/new_{date_str}.htm"
    summary_href = f"new_{date_str}.htm"

    # Copy-paste snippets
    print("\n" + "="*40)
    print("1. Table Row for /home/home.htm:")
    print("="*40)
    print(t.HOME_ROW_TEMPLATE.format(href=home_href, date_display=date_display, title=title_str))

    print("="*40)
    print("2. Table Row for /new/new_sum.htm:")
    print("="*40)
    print(t.SUMMARY_ROW_TEMPLATE.format(href=summary_href, date_display=date_display, title=title_str))

    # Article building loop
    print("="*40)
    print(f"Building article body for new_{date_str}.htm...")
    print("="*40)

    body_elements = [t.ARTICLE_TITLE_TEMPLATE.format(headline=title_str)]
    text_paragraphs = []
    img_counter = 1

    while True:
        mode = input("\nAdd content block? [t = text, p = picture, quit = finish]: ").strip().lower()

        if mode == 'quit':
            break
        elif mode == 't':
            paragraph = input("Enter paragraph text: ").strip()
            if paragraph:
                text_paragraphs.append(paragraph)
        elif mode == 'p':
            text_block = flush_text_block(text_paragraphs)
            if text_block:
                body_elements.append(text_block)
                text_paragraphs = []

            caption = input("Enter picture caption: ").strip()
            ext = input("Enter picture extension (e.g., jpg, png): ").strip().lstrip('.')

            img_html = t.IMG_BLOCK_TEMPLATE.format(
                date=date_str,
                img_num=img_counter,
                ext=ext,
                caption=caption
            )
            body_elements.append(img_html)
            img_counter += 1

    text_block = flush_text_block(text_paragraphs)
    if text_block:
        body_elements.append(text_block)

    # Final assembly
    full_body = "\n\n".join(body_elements)
    final_article = t.ARTICLE_WRAPPER_TEMPLATE.format(content=full_body)

    output_path = Path(f"new_{date_str}.htm")
    output_path.write_text(final_article, encoding="utf-8")
    print(f"\nSaved to '{output_path}'")

if __name__ == "__main__":
    main()