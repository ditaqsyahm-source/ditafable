#!/usr/bin/env python3
"""
Master Curriculum Content Packet Generator for DITA-04 (@ditafable)
Generates bespoke, non-repetitive, child-developmentally grounded bedtime fable stories
targeted at 48-56s (YT Shorts <=58s) with 9 unique 3D Pixar 1-to-1 story plates.
"""

import os
import sys
import json
import re
import hashlib

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CURRICULUM_DIR = os.path.join(ROOT_DIR, "curriculum")
MASTER_CURRICULUM = os.path.join(CURRICULUM_DIR, "master_curriculum_180_days.json")

ANIMAL_EN_MAP = [
    ("singa", "adorable young lion cub with golden mane"),
    ("kambing", "fluffy mountain goat kid with tiny curved horns"),
    ("walet", "graceful swiftlet bird with sleek midnight-blue wings"),
    ("burung", "gentle woodland songbird with bright feathers"),
    ("kancil", "clever miniature mouse deer with glossy brown coat"),
    ("kura-kura", "warm-eyed friendly tortoise with patterned emerald shell"),
    ("harimau", "small playful tiger cub with soft amber stripes"),
    ("musang", "curious little palm civet with bushy striped tail"),
    ("berang-berang", "cheerful river otter family with sleek wet fur"),
    ("serigala", "gentle silver wolf with tired kind amber eyes"),
    ("gajah", "baby elephant calf with floppy ears and kind eyes"),
    ("kelinci", "soft cream bunny with long floppy ears"),
    ("tupai", "lively squirrel with fluffy auburn tail"),
    ("rusa", "graceful spotted fawn with slender legs"),
    ("bebek", "cute golden duckling with soft downy feathers"),
    ("katak", "cheerful green tree frog on a dewy leaf"),
]

OPENERS_BY_SETTING = {
    "water": [
        "Saat senja menyentuh permukaan telaga yang bening,",
        "Di tepi aliran sungai hutan yang berkilau keemasan,",
        "Ketika riak danau memantulkan cahaya lentera kunang-kunang,",
    ],
    "sky": [
        "Tinggi di atas tebing batu yang diterpa angin malam yang sejuk,",
        "Di puncak dahan pohon kenari yang menyapa cahaya bulan sabit,",
        "Di balik rerimbunan kanopi hutan tempat angin berbisik lembut,",
    ],
    "meadow": [
        "Di padang rumput hijau yang mulai diselimuti embun senja,",
        "Sepanjang jalan setapak berlumut di lembah pegunungan yang tenang,",
        "Di hamparan bunga liar tempat kumbang-kumbang bersiap pulang,",
    ],
    "forest": [
        "Di jantung hutan rimba yang harum oleh aroma kayu manis dan pinus,",
        "Di dekat gua kristal kecil yang memantulkan sinar rembulan,",
        "Ketika pepohonan raksasa meneduhkan sudut rimba yang damai,",
    ],
}

CLOSINGS = [
    "Sekarang, tarik selimut hangatmu, pejamkan mata pelan-pelan... selamat tidur, dan mimpi indah.",
    "Langit malam sudah bertabur bintang kecil untuk menjagamu. Pejamkan mata dengan tenang, selamat tidur.",
    "Rimba pun terlelap dalam pelukan angin malam. Tarik napas halus, pejamkan mata, dan mimpi indah.",
    "Bintang-bintang kini berkedip lembut mengucapkan selamat malam. Tutup matamu perlahan, tidur yang nyenyak ya.",
]

def _extract_characters(character_cast):
    parts = [c.strip() for c in re.split(r"\s*&\s*", character_cast) if c.strip()]
    main = parts[0] if parts else "Sahabat Rimba"
    second = parts[1] if len(parts) > 1 else "Penghuni Rimba"
    return main, second

def _translate_cast_en(cast_text):
    low = cast_text.lower()
    matched = [en for id_kw, en in ANIMAL_EN_MAP if id_kw in low]
    return matched if matched else ["adorable woodland animal creature with expressive warm eyes"]

def _detect_setting(corpus):
    low = corpus.lower()
    if any(k in low for k in ["sungai", "ikan", "kolam", "danau", "teratai", "bebek", "katak", "berang-berang", "air", "laut"]):
        return "water", "crystal forest riverbanks and blooming water lilies under golden twilight"
    if any(k in low for k in ["pohon", "tupai", "burung", "walet", "ranting", "kenari", "tebing", "angin", "bintang", "awan"]):
        return "sky", "high mossy cliff ledges and ancient canopy branches under starry twilight sky"
    if any(k in low for k in ["kambing", "gajah", "singa", "padang", "rumput", "kelinci", "rusa", "kancil", "bukit"]):
        return "meadow", "lush emerald highland meadow dotted with wildflowers and gentle fireflies"
    return "forest", "enchanted mossy fairytale woodland glowing with warm lanterns and soft twilight rays"

def _topic_anchor(topic_title):
    # Clean topic core for natural narrative weaving
    clean = re.sub(r"\([^)]*\)", "", topic_title).strip()
    return clean

def generate_bespoke_fable_script(day_num, topic_title, character_cast, core_moral_message, week_theme, pillar_id):
    char_main, char_second = _extract_characters(character_cast)
    setting_key, _ = _detect_setting(f"{topic_title} {character_cast}")
    opener = OPENERS_BY_SETTING[setting_key][day_num % len(OPENERS_BY_SETTING[setting_key])]
    closing = CLOSINGS[day_num % len(CLOSINGS)]
    moral = core_moral_message.strip().rstrip(".")
    topic_focus = _topic_anchor(topic_title)
    p_code = str(pillar_id).upper()

    # Craft 6 varied narrative beats (~105-115 words total so TTS -3% stays <=58s YT Shorts)
    if "P1" in p_code:
        mid = (
            f"{opener} {char_main} menghadapi ujian kecil tentang {topic_focus.lower()}. "
            f"Awalnya hati {char_main} sempat gentar membayangkan teguran dari {char_second}. "
            f"Namun ia memilih menarik napas tenang dan berbicara jujur sejelas embun pagi. "
            f"{char_second} pun tersenyum teduh sambil berkata, 'Keberanian mengakui kebenaran selalu menjaga hati tetap ringan.'"
        )
    elif "P2" in p_code:
        mid = (
            f"{opener} {char_main} menyaksikan {char_second} membutuhkan uluran tangan saat menempuh hari yang berat. "
            f"Tanpa banyak bicara, {char_main} membagikan bekal terbaik miliknya dengan sepenuh ketulusan hati. "
            f"Di bawah naungan ranting rimba yang teduh, kebersamaan hangat langsung mencairkan rasa lelah mereka. "
            f"Kisah {topic_focus.lower()} malam itu membuktikan bahwa berbagi tidak pernah membuat kita kekurangan."
        )
    elif "P3" in p_code:
        mid = (
            f"{opener} {char_main} memulai langkah kecilnya melalui kisah {topic_focus.lower()}. "
            f"Meski tantangan dari {char_second} sempat menguji kesabarannya berkali-kali, {char_main} tetap tekun menata setiap bagian dengan teliti. "
            f"Satu per satu usaha sabarnya berbuah indah saat cahaya keemasan menyentuh ujung hutan. "
            f"Ketekunan yang lembut selalu mengantar langkah kecil menuju karya besar."
        )
    elif "P4" in p_code:
        mid = (
            f"{opener} {char_main} tersadar dari kekeliruan saat menghadapi {char_second}. "
            f"Dalam peristiwa {topic_focus.lower()} itu, {char_main} belajar mendengarkan dengan rendah hati tanpa merasa paling cepat atau paling hebat. "
            f"{char_second} menyambut permintaan maaf tersebut dengan anggukan penuh kebijaksanaan yang menenangkan suasana hutan. "
            f"Kerendahan hati menjadikan persahabatan rimba kokoh bagai akar kayu tua."
        )
    elif "P5" in p_code:
        mid = (
            f"{opener} suara gemuruh emosi sempat mengusik ketenangan hati {char_main} bersama {char_second}. "
            f"Terinspirasi dari {topic_focus.lower()}, {char_main} berhenti sejenak, menghitung tarikan napasnya dengan perlahan, lalu membiarkan rasa kesal larut bersama angin senja. "
            f"Hatinya kembali jernih bagai cermin telaga di bawah sinar bulan yang tenang. "
            f"Ketenteraman batin membuat segala masalah terasa jauh lebih ringan."
        )
    else:
        mid = (
            f"{opener} {char_main} dan {char_second} bekerja berdampingan dalam kisah {topic_focus.lower()}. "
            f"Ketika rintangan tampak sulit diurai sendirian, mereka saling bertukar akal sehat dan menyatukan tenaga dengan riang gembira. "
            f"Pintu jalan keluar akhirnya terbuka indah sebelum malam tiba di seluruh penjuru rimba. "
            f"Persatuan dan kecerdikan yang santun selalu menghadirkan cahaya harapan."
        )

    story = f"{mid} Ingatlah pesan indah ini: {moral}. {closing}"
    words = story.split()
    return story, len(words)

def generate_visual_cues(day_num, topic_title, character_cast):
    _, setting_en = _detect_setting(f"{topic_title} {character_cast}")
    animals_en = _translate_cast_en(character_cast)
    a1 = animals_en[0]
    a2 = animals_en[1] if len(animals_en) > 1 else "tiny glowing fireflies hovering nearby"
    topic_clean = _topic_anchor(topic_title)
    anatomy_rule = "authentic four-legged animal posture naturally grounded, never humanoid standing"

    # 9 distinct plates synced 1-to-1 (~6.0s each) covering setting, conflict, action, emotional beat, and peaceful bedtime sleep
    scenes_spec = [
        (0.0, 6.0, f"Establishing wide shot in 3D Pixar storybook style, {setting_en}, warm golden-hour rim light, shallow depth of field"),
        (6.0, 12.0, f"Introduction of {a1} resting in {setting_en}, {anatomy_rule}, soft bokeh sparkles, storybook theme of {topic_clean[:45]}"),
        (12.0, 18.0, f"Medium shot of {a1} noticing subtle challenge ahead, expressive gentle eyes, {anatomy_rule}, moody twilight shadows"),
        (18.0, 24.0, f"3D Pixar scene of {a1} beside {a2} in {setting_en}, honest emotional dialogue atmosphere, soft amber bounce light"),
        (24.0, 31.0, f"Close-up warm empathetic expression of {a1} making a kind thoughtful choice, {anatomy_rule}, volumetric forest glow"),
        (31.0, 38.0, f"Heartwarming cooperation between {a1} and {a2}, gentle glowing dust particles rising in the peaceful forest air"),
        (38.0, 44.0, f"Radiant peaceful resolution under twilight canopy, {a1} and {a2} calm together in harmony, golden lantern warmth"),
        (44.0, 50.0, f"Tranquil twilight transition as crescent moon rises over {setting_en}, soft blue-gold dreamy color palette"),
        (50.0, 56.0, f"Cozy bedtime finale: {a1} curled up peacefully fast asleep under starry sky and fireflies, lullaby storybook atmosphere"),
    ]

    return [
        {
            "scene_id": f"SCENE_{idx:02d}",
            "timecode": f"00:{int(ts):02d} - 00:{int(te):02d}",
            "timeStart": ts,
            "timeEnd": te,
            "prompt": f"{p}, Disney Pixar 3D animated film aesthetic, rich fur feather texture, family-friendly bedtime lighting --ar 9:16",
        }
        for idx, (ts, te, p) in enumerate(scenes_spec, 1)
    ]

def generate_packet(day_info, week_theme, week_num):
    day_num = day_info["day_number"]
    topic_title = day_info["topic_title"]
    character_cast = day_info["character_cast"]
    core_moral = day_info["core_moral_message"]
    pillar_name = day_info.get("pillar_name", "Nilai Budi Pekerti Anak")
    pillar_id = day_info.get("pillar_id", "P1")

    script_text, word_count = generate_bespoke_fable_script(
        day_num, topic_title, character_cast, core_moral, week_theme, pillar_id
    )
    visual_cues = generate_visual_cues(day_num, topic_title, character_cast)

    pillar_tag = re.sub(r"[^a-z0-9]", "", pillar_name.lower())[:18] or "budipekerti"
    caption = (
        f"{topic_title}\n\n"
        f"Kisah {character_cast} malam ini mengajarkan: {core_moral}\n\n"
        f"Putar dongeng audio-visual tenang ini untuk menemani si kecil terlelap dengan hati damai.\n\n"
        f"#DitaDongeng #FabelAnak #{pillar_tag} #DongengSebelumTidur #CeritaAnak #ParentingIslami"
    )

    clean_title = topic_title[:92].strip()
    packet = {
        "metadata": {
            "channel_id": "DITA-04",
            "channel_name": "Dita Dongeng & Fabel",
            "handle": "@ditafable",
            "day_number": day_num,
            "cycle_number": week_num,
            "cycle_theme": week_theme,
            "topic_pillar_id": pillar_id,
            "topic_pillar_name": pillar_name,
            "moral_quote": core_moral,
            "moral_speaker": "Pesan Hikmah Dongeng",
            "narrative_format_id": day_info.get("narrative_format", "F1"),
            "narrative_format_name": "Kisah Moral Pengantar Tidur Ramah Anak",
            "emotional_trigger": "Kehangatan, Empati & Kedamaian Batin",
            "visual_pacing": "3D Pixar Storybook 9-Plate Sinematik",
            "target_duration_range": "48-56 detik",
            "target_audience": "Balita & anak usia dini (3-8 tahun) bersama orang tua (Ayah & Bunda)",
            "created_by": "Dita Fable Editorial Architect",
            "intended_duration_seconds": 54
        },
        "verbatim_script_master": {
            "full_spoken_text_id": script_text,
            "word_count": word_count,
            "target_duration_seconds": 54,
            "moral_quote": core_moral,
            "moral_speaker": "Pesan Hikmah Dongeng",
            "voice_id": "id-ID-GadisNeural",
            "speed_multiplier": 1.0,
            "tone_notes": "Warm bedtime storytelling, soothing, expressive, calming bedtime cadence."
        },
        "script_text": script_text,
        "social_fleet_distribution_metadata": {
            "title": clean_title,
            "caption": caption,
            "tags": [
                "dongeng anak",
                "fabel anak",
                "cerita anak",
                "bedtime story",
                pillar_name.lower(),
                "ditafable",
                "dongeng sebelum tidur"
            ]
        },
        "production_prompts_for_fullmontage": {
            "midjourney_flux_visual_cues": visual_cues
        }
    }
    return packet

def main():
    if not os.path.exists(MASTER_CURRICULUM):
        print(f"Error: master curriculum not found at {MASTER_CURRICULUM}")
        sys.exit(1)

    with open(MASTER_CURRICULUM, "r", encoding="utf-8") as f:
        curriculum = json.load(f)

    # Preserve Days 001..028 already published; regenerate Days 029..182 cleanly
    start_day = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 29
    generated_count = 0

    for week in curriculum:
        week_num = week.get("week_number", 1)
        week_theme = week.get("theme_title", "Nilai Karakter Luhur Anak")
        for day in week.get("days", []):
            d_num = day.get("day_number")
            if d_num >= start_day:
                packet = generate_packet(day, week_theme, week_num)
                out_path = os.path.join(CURRICULUM_DIR, f"content_packet_day_{d_num:03d}.json")
                with open(out_path, "w", encoding="utf-8") as f:
                    json.dump(packet, f, indent=2, ensure_ascii=False)
                generated_count += 1

    print(f"Successfully generated {generated_count} rich 9-plate content packets (Days {start_day} - 182).")

if __name__ == "__main__":
    main()
