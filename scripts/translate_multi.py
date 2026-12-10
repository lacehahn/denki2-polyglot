#!/usr/bin/env python3
"""用本地 Qwen 把 denki2 的知识要点翻译成多种语言（越南语/印地语）。

用法: python3 translate_multi.py vi
      python3 translate_multi.py hi
      python3 translate_multi.py vi hi   # 依次处理
"""
import json
import os
import sys
import time

import requests

BASE = "http://127.0.0.1:8000/v1"
SRC = os.path.expanduser("~/workspace/denki2-release/data/concepts.json")

LANGS = {
    "vi": {
        "name": "ベトナム語",
        "system": (
            "Bạn là chuyên gia về công trình điện tại Nhật Bản. "
            "Bạn dịch nội dung học tập chứng chỉ kỹ sư điện hạng 2 (第二種電気工事士) sang tiếng Việt. "
            "Giữ nguyên thuật ngữ tiếng Nhật và thêm bản dịch tiếng Việt trong ngoặc ở lần xuất hiện đầu tiên "
            "(ví dụ: 配線用遮断器 (cầu dao tự động)). "
            "Chỉ xuất bản dịch, không giải thích thêm."
        ),
    },
    "hi": {
        "name": "ヒンディー語",
        "system": (
            "आप जापान में विद्युत कार्य के विशेषज्ञ हैं। "
            "आप द्वितीय श्रेणी विद्युत कार्यकर्ता (第二種電気工事士) प्रमाणन की अध्ययन सामग्री का हिंदी में अनुवाद करते हैं। "
            "जापानी तकनीकी शब्दों को यथावत रखें और पहली बार आने पर कोष्ठक में हिंदी अनुवाद जोड़ें "
            "(उदाहरण: 配線用遮断器 (सर्किट ब्रेकर))। "
            "केवल अनुवाद दें, कोई अतिरिक्त व्याख्या नहीं।"
        ),
    },
}


def model_id():
    return requests.get(f"{BASE}/models", timeout=10).json()["data"][0]["id"]


def translate(model, system, title, body):
    r = requests.post(
        f"{BASE}/chat/completions",
        json={
            "model": model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": f"【タイトル】\n{title}\n\n【本文】\n{body}"},
            ],
            "max_tokens": 1400,
            "temperature": 0.3,
            "chat_template_kwargs": {"enable_thinking": False},
        },
        timeout=300,
    )
    r.raise_for_status()
    m = r.json()["choices"][0]["message"]
    return (m.get("content") or m.get("reasoning_content") or "").strip()


def clean(text):
    """去掉模型可能带出的 【标题】/【本文】 标记，拆成标题+正文。"""
    import re
    t = re.sub(r"^\s*【(タイトル|标题|제목|Titel)】\s*", "", text)
    parts = re.split(r"【(本文|本文|본문|Text)】", t)
    if len(parts) >= 3:
        return parts[0].strip(), parts[-1].strip()
    lines = [ln for ln in t.splitlines() if ln.strip()]
    if len(lines) <= 1:
        return "", t.strip()
    return lines[0].strip("*# "), "\n".join(lines[1:]).strip()


def run_lang(lang):
    cfg = LANGS[lang]
    out_path = os.path.expanduser(f"~/workspace/denki2-release/data/concepts_{lang}.json")
    src = json.load(open(SRC))
    existing = json.load(open(out_path)) if os.path.exists(out_path) else {}
    concepts = [(s["name"], ch["name"], c)
                for s in src["subjects"] for ch in s.get("chapters", [])
                for c in ch.get("concepts", [])]
    todo = [(s, ch, c) for s, ch, c in concepts if c["id"] not in existing]
    print(f"=== {lang} ({cfg['name']}): {len(todo)} / {len(concepts)} 件 ===", flush=True)
    if not todo:
        print(f"{lang} 完了済み", flush=True)
        return
    mid = model_id()
    t0 = time.time()
    for i, (subj, chap, c) in enumerate(todo, 1):
        try:
            raw = translate(mid, cfg["system"], c["title"], c["body"])
            t_title, t_body = clean(raw)
            existing[c["id"]] = {
                "title": t_title[:200] or c["title"],
                "body": t_body,
                "subject": subj,
                "chapter": chap,
            }
            json.dump(existing, open(out_path, "w"), ensure_ascii=False, indent=1)
            el = time.time() - t0
            print(f"[{lang} {i}/{len(todo)}] {c['id']} ✓ {len(t_body)}字 "
                  f"({el/60:.1f}分, {el/i:.1f}s/件)", flush=True)
        except Exception as e:
            print(f"[{lang} {i}/{len(todo)}] {c['id']} ✗ {e}", flush=True)
            time.sleep(3)
    print(f"{lang} 完了: {len(existing)} 件 -> {out_path}", flush=True)


if __name__ == "__main__":
    langs = sys.argv[1:] or ["vi", "hi"]
    for lg in langs:
        if lg not in LANGS:
            sys.exit(f"未対応言語: {lg}")
        run_lang(lg)
