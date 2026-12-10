#!/usr/bin/env python3
"""把 denki2 的知识要点用本地 Qwen 翻成中文，生成 concepts_zh.json。

- 断点续跑：已翻译的跳过
- 串行调用（一次一个，避免内存压力）
- 输出：{conceptId: {"title_zh": ..., "body_zh": ...}}
"""
import json
import os
import sys
import time

import requests

BASE = "http://127.0.0.1:8000/v1"
SRC = os.path.expanduser("~/workspace/denki2-release/data/concepts.json")
OUT = os.path.expanduser("~/workspace/denki2-release/data/concepts_zh.json")

SYSTEM = (
    "あなたは日本の電気工事の専門家です。第二種電気工事士の学習内容を"
    "中国語（簡体字）に翻訳します。"
    "専門用語は日本語のまま残し、初出時に括弧で中国語を添えてください"
    "（例：配線用遮断器（配电用断路器））。"
    "訳文のみを出力し、説明や前置きは書かないでください。"
)


def model_id():
    d = requests.get(f"{BASE}/models", timeout=10).json()
    return d["data"][0]["id"]


def translate(model, title, body):
    prompt = f"【タイトル】\n{title}\n\n【本文】\n{body}"
    r = requests.post(
        f"{BASE}/chat/completions",
        json={
            "model": model,
            "messages": [
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": prompt},
            ],
            "max_tokens": 1200,
            "temperature": 0.3,
            "chat_template_kwargs": {"enable_thinking": False},
        },
        timeout=300,
    )
    r.raise_for_status()
    msg = r.json()["choices"][0]["message"]
    return (msg.get("content") or msg.get("reasoning_content") or "").strip()


def main():
    src = json.load(open(SRC))
    existing = {}
    if os.path.exists(OUT):
        existing = json.load(open(OUT))
        print(f"既存: {len(existing)} 件（続きから）")

    concepts = []
    for s in src["subjects"]:
        for ch in s.get("chapters", []):
            for c in ch.get("concepts", []):
                concepts.append((s["name"], ch["name"], c))

    todo = [(s, ch, c) for s, ch, c in concepts if c["id"] not in existing]
    print(f"翻訳対象: {len(todo)} / {len(concepts)} 件")
    if not todo:
        print("完了済み")
        return

    mid = model_id()
    print(f"model: {mid}")
    t0 = time.time()

    for i, (subj, chap, c) in enumerate(todo, 1):
        try:
            text = translate(mid, c["title"], c["body"])
            # 第一行视作标题译文，其余为正文
            lines = [ln for ln in text.splitlines() if ln.strip()]
            title_zh = lines[0].strip("*# ") if lines else ""
            body_zh = "\n".join(lines[1:]).strip() if len(lines) > 1 else text
            existing[c["id"]] = {
                "title_zh": title_zh[:200],
                "body_zh": body_zh,
                "subject": subj,
                "chapter": chap,
            }
            json.dump(existing, open(OUT, "w"), ensure_ascii=False, indent=1)
            el = time.time() - t0
            print(f"[{i}/{len(todo)}] {c['id']} ✓ {len(body_zh)}字 "
                  f"(累計 {el/60:.1f}分, 平均 {el/i:.1f}s/件)", flush=True)
        except Exception as e:
            print(f"[{i}/{len(todo)}] {c['id']} ✗ {e}", flush=True)
            time.sleep(3)

    print(f"完了: {len(existing)} 件 -> {OUT}")


if __name__ == "__main__":
    main()
