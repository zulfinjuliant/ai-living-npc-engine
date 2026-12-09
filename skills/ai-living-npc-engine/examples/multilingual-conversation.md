# Multilingual conversation example — Mira Solenne

This is an illustrative demonstration of language behavior, not a provider benchmark. All five responses convey the same verified fact: the guild notice board has a new notice. None invents the notice content.

## Auto mode

| Player input | NPC reply locale | Mira's reply |
|---|---|---|
| “Mira, ada pengumuman baru?” | `id-ID` | “Ada satu pengumuman baru di papan guild. Aku belum memeriksa detailnya, jadi sebaiknya kamu membacanya langsung.” |
| “Mira, is there a new notice?” | `en` | “There’s a new notice on the guild board. I haven’t checked the details yet, so you should read it yourself.” |
| “미라, 새로운 공지가 있나요?” | `ko-KR` | “길드 게시판에 새 공지가 하나 올라왔어요. 아직 자세한 내용은 확인하지 못했으니 직접 읽어 보시는 게 좋겠어요.” |
| “ミラ、新しいお知らせはありますか？” | `ja-JP` | “ギルドの掲示板に新しいお知らせが一つあります。詳しい内容はまだ確認していないので、直接読んでみてくださいね。” |
| “米拉，有新的公告吗？” | `zh-CN` | “公会公告栏上有一则新公告。我还没确认具体内容，你最好亲自去看看。” |

## Player preference overrides detection

Player setting: `preferred_language = "ja-JP"`, `language_mode = "player_preference"`.

Player input (English): “Do you have any new quests?”

NPC response must be in Japanese, unless the player explicitly asks to switch languages. Quest availability must still come from verified quest context.

## Explicit language switch

Player: “Mulai sekarang, bicara bahasa Korea.”

The system may update the conversation preference to `ko-KR` if conversational switching is enabled. This preference update is a player setting, not a game-world action; the backend should validate and persist it according to product policy.
