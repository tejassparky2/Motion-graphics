"""Mythology video 29 (Hindi only; owner, 1 Dec 2026: "Make 1 video only hindi for today upload follow data and
research"): King Nimi lives in everyone's eyelids. Picked from the 30 Nov 2026 research (story_selection.md #1, score
9.5): a body-level, self-relevant claim ("every time YOU blink"), little known, and a different kind from video 28
(after-death): a curse-and-boon / nature-origin story from a different text (Vishnu Purana, Bhagavata). Built to the
new playbook: claim in line 1 (<= 4.5 s), the exact question in line 2, a guess prompt before the reveal, one awe
beat ("I want to live in the eyes of every being"), the hook answered inside the reel, a callback, and a two-sided
ending question. Names: Nimi, Vasishtha (Indra and Janaka/Sita only in passing). Target 60-80 s.

Facts:
- Bhagavata Purana 9.13.1-11 (vedabase, Prabhupada tr.): Nimi asks Vasishtha to be chief priest; Vasishtha is already
  engaged for Indra's sacrifice and says "wait for me until then"; Nimi, thinking "this life is flickering", begins
  with other priests; Vasishtha returns and curses: "May the material body of Nimi ... immediately fall"; Nimi
  answers "your body also will fall"; both give up their bodies (9.13.5-6); Nimi's body "was preserved in fragrant
  substances" (9.13.7); at the end the sages ask the gods to bring him back in that body; Nimi: "Please do not
  imprison me again in a material body" (9.13.10); the gods let him be "manifest or unmanifest" (9.13.11).
- Vishnu Purana 4.5 (Wilson): Nimi wishes "to dwell in the eyes of all beings ... in consequence of which their
  eyelids are ever opening and shutting" (quoted in the research notes; the same outcome is cited to VP 4.5 by
  Cappeller's Sanskrit dictionary and Vettam Mani's Puranic Encyclopaedia: "let him live in the eyelids of all
  living beings"). The reel names the Vishnu Purana for the eyelid line, since the Bhagavata says only "manifest or
  unmanifest".
- Bhagavata 9.13.12-13: the sages churned the body and a son was born, called Janaka (unusual birth), Vaideha (from
  a bodiless father), Mithila (from the churning); 9.13.18: a later Janaka of this line, Shiradhvaja, is Sita's father.
- Left out because versions differ: whether Nimi was asleep when cursed, and which priest replaced Vasishtha
  (Gautama in some retellings, unnamed "other priests" in the Bhagavata).
- "Nimesha" is the Sanskrit word for a blink (stated as a word fact, not as the story's own etymology).
"""
from channel import ASSETS_ROOT, MUSIC, NARRATORS, NARRATOR_LABEL, REVEAL_GAP, TAIL  # noqa: F401

KIND = "curse and boon / nature origin (the body)"
SOURCE_TEXT = "Bhagavata Purana 9.13; Vishnu Purana 4.5"

G = REVEAL_GAP
SCRIPTS = {   # one short, whole sentence per line, so every sentence gets its own take and a real pause after it
    "hi": [
        dict(id="n01", text="हर बार जब आप पलक झपकाते हो, उसमें एक मरा हुआ राजा रहता है।"),
        dict(id="n02", text="पर एक राजा, हमारी आँखों में पहुँचा कैसे?", gap=G),
        dict(id="n03", text="उस राजा का नाम था निमि।"),
        dict(id="n04", text="निमि एक बहुत बड़ा यज्ञ करना चाहते थे, यानी एक बड़ी पूजा।"),
        dict(id="n05", text="उन्होंने अपने गुरु वशिष्ठ को बुलाया।"),
        dict(id="n06", text="पर गुरु बोले: पहले मैं इंद्र की पूजा कराऊँगा, तुम रुको।"),
        dict(id="n07", text="निमि ने सोचा: ज़िंदगी का क्या भरोसा?"),
        dict(id="n08", text="और उन्होंने दूसरे पंडितों से पूजा शुरू करवा दी।", gap=G),
        dict(id="n09", text="गुरु लौटे, तो आग बबूला हो गए।"),
        dict(id="n10", text="उन्होंने श्राप दिया, यानी बद्दुआ: तुम्हारा शरीर गिर जाए!"),
        dict(id="n11", text="निमि ने भी पलटकर श्राप दिया: आपका शरीर भी गिर जाए!", gap=G),
        dict(id="n12", text="और उसी पल, दोनों के शरीर छूट गए।", gap=G),
        dict(id="n13", text="निमि का शरीर, खुशबूदार तेलों में संभालकर रखा गया।"),
        dict(id="n14", text="पूजा पूरी हुई, तो देवता बोले: हम तुम्हें शरीर वापस दे सकते हैं।", gap=G),
        dict(id="n15", text="सोचिए, निमि ने क्या माँगा होगा?", gap=0.9),
        dict(id="n16", text="निमि बोले: मुझे दोबारा किसी शरीर में मत बाँधो।"),
        dict(id="n17", text="मैं हर जीव की आँखों में रहना चाहता हूँ।", gap=G),
        dict(id="n18", text="विष्णु पुराण कहता है, तभी से सबकी पलकें खुलती और बंद होती हैं।", gap=G),
        dict(id="n19", text="संस्कृत में पलक झपकने को, आज भी निमेष कहते हैं।"),
        dict(id="n20", text="और निमि के वंश में ही आगे, सीता माँ के पिता जनक हुए।", gap=G),
        dict(id="n21", text="तो अगली बार पलक झपकाओ, तो याद रखना, निमि वहीं है।", gap=G),
        dict(id="n22", text="आप होते, तो शरीर वापस लेते, या आँखों में रहना चुनते? कमेंट में बताओ।"),
    ],
}

_SOURCES = ["Vishnu Purana 4.5", "Bhagavata Purana 9.13"]
METADATA = {
    "hi": dict(
        title="Aapki palkon mein ek mara hua raja rehta hai?",
        caption="Har baar jab aap palak jhapkaate ho, usmein ek mara hua raja rehta hai 😳\n\n"
                "Raja Nimi aur Guru Vashishth ne ek doosre ko shraap diya, aur dono ke shareer chhoot gaye. Devta "
                "Nimi ko shareer waapas dene aaye, par Nimi ne kuch aur maanga: har jeev ki aankhon mein rehna. "
                "Vishnu Puran kehta hai, tabhi se sabki palkein khulti aur band hoti hain.\n\n"
                "Aap hote, toh shareer waapas lete ya aankhon mein rehte? Comment mein batao 👇",
        yt_title="Aapki Palkon Mein Ek Mara Hua Raja Rehta Hai? 😳 | Raja Nimi | Vishnu Puran",
        yt_description="Raja Nimi ek bada yagya karna chahte the. Guru Vashishth ne kaha: pehle main Indra ki pooja "
                       "karaunga, tum ruko. Nimi ne nahi ruka, aur doosre panditon se pooja shuru karwa di. Guru ne "
                       "shraap diya: tumhara shareer gir jaaye. Nimi ne bhi palatkar wahi shraap diya, aur dono ke "
                       "shareer chhoot gaye. Pooja ke ant mein devtaon ne Nimi ko shareer waapas dena chaha, par Nimi "
                       "ne maana kar diya aur har jeev ki aankhon mein rehna maanga. Vishnu Puran kehta hai, tabhi se "
                       "palkein khulti aur band hoti hain. Sanskrit mein palak jhapakne ko aaj bhi 'nimesh' kehte hain, "
                       "aur Nimi ke vansh mein hi aage Sita Maa ke pita Janak hue.",
        hashtags=["#rajanimi", "#vishnupuran", "#palak", "#mythology", "#hindu"],
        pinned_comment="Aap hote, toh shareer waapas lete ya aankhon mein rehte? 👇",
        sources=_SOURCES),
}

USED_ASSETS, CREDITS_FILES = [], []      # everything in this video is drawn in code


def draw(cr, t, tl):
    import scenes_nimi as S
    S.draw(cr, t, tl)


def sfx(tl):
    import scenes_nimi as S
    return S.sfx(tl)
