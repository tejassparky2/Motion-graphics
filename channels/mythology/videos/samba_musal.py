"""Mythology video 29 (Hindi only; owner, 1 Dec 2026: "Make 1 video only hindi for today upload follow data and
research", then, after rejecting the Nimi reel ("Not good story na well explained"), picked "1": a new story).
Krishna's son Samba is dressed as a pregnant woman to fool the sages; the curse makes him "give birth" to an iron
club; the club is ground to powder and thrown into the sea, but its powder grows into canes that the clan later
kills each other with, and its last lump, swallowed by a fish, becomes the arrowhead that strikes Krishna's foot.
Our winners' pattern: an impossible-sounding true claim (a man gives birth, like the pregnant king), real stakes,
a clear chain of cause and effect, a twist at the end. Every step is said in plain words for a child (clarity beats
the 60-80 s rule: owner's Nimi feedback). Names: Samba and Krishna; everyone else is a role (the boys, the sages, the
king, a hunter). Respect: Krishna is never shown hurt in close-up; the text's own frame is kept: "this was My own
wish", he blesses the hunter.

Facts (Bhagavata Purana, canto 11, vedabase / Prabhupada translation):
- 11.1.11-15: at Pindaraka near Dvaraka, great sages (Vishvamitra, Durvasa, Narada and others); the Yadu boys bring
  "Samba, son of Jambavati, dressed in woman's garb" and ask whether "this black-eyed pregnant woman" will have a boy
  or a girl.
- 11.1.16: "Fools! She will bear you an iron club that will destroy your entire dynasty."
- 11.1.17-19: they open the cloth: "therein was an iron club"; they take it to King Ugrasena (Ahuka).
- 11.1.21-23: he has it ground and throws the pieces and the remaining lump into the ocean; the waves carry the bits
  back to the shore, where they "grew into tall, sharp canes"; a fish swallows the lump; fishermen catch it; the
  hunter Jara fixes the lump as an arrowhead.
- 11.30.10-23: at Prabhasa the Yadavas drink, quarrel and fight; the canes they pull up "changed into iron rods as
  hard as thunderbolts"; "sons fought with fathers, brothers with brothers"; no man is left.
- 11.30.27-39: Krishna sits under a tree; Jara "mistook the Lord's foot for a deer's face" and shoots; Krishna:
  "do not fear ... What has been done is actually My own desire", and sends him to heaven.
- The same story is in the Mahabharata, Mausala Parva 1-4 (not quoted on screen: the reel follows the Bhagavata).
"""
from channel import ASSETS_ROOT, MUSIC, NARRATORS, NARRATOR_LABEL, REVEAL_GAP, TAIL  # noqa: F401

KIND = "curse with a chain of consequences (strange birth)"
SOURCE_TEXT = "Bhagavata Purana 11.1, 11.30; Mahabharata Mausala Parva 1-4"

G = REVEAL_GAP
SCRIPTS = {   # one short, whole sentence per line, so every sentence gets its own take and a real pause after it
    "hi": [
        dict(id="m01", text="कृष्ण के पैर में जो तीर लगा, वो एक मज़ाक से पैदा हुआ था।"),
        dict(id="m02", text="पर एक मज़ाक से, तीर कैसे बन सकता है?", gap=G),
        dict(id="m03", text="द्वारका में कृष्ण का बेटा साम्ब, और उसके दोस्त बहुत शरारती थे।"),
        dict(id="m04", text="एक दिन वहाँ कुछ बहुत बड़े ऋषि आए।"),
        dict(id="m05", text="लड़कों ने सोचा, चलो ऋषियों के साथ मज़ाक करते हैं।"),
        dict(id="m06", text="उन्होंने साम्ब को औरत के कपड़े पहनाए।"),
        dict(id="m07", text="और उसके पेट पर कपड़ा बाँध दिया, ताकि वो गर्भवती औरत लगे।"),
        dict(id="m08", text="फिर ऋषियों से पूछा: बताइए, इसके पेट में बेटा है या बेटी?", gap=G),
        dict(id="m09", text="ऋषि समझ गए, कि ये उनका मज़ाक उड़ाया जा रहा है।"),
        dict(id="m10", text="उन्होंने गुस्से में श्राप दिया, यानी बद्दुआ।"),
        dict(id="m11", text="ये एक लोहे का मूसल पैदा करेगा, यानी लोहे का भारी डंडा।"),
        dict(id="m12", text="और वही मूसल, तुम्हारे पूरे वंश को खत्म कर देगा!", gap=G),
        dict(id="m13", text="लड़के हँसते हुए, साम्ब के पेट से कपड़ा खोलने लगे।"),
        dict(id="m14", text="पर कपड़े के अंदर, सच में एक लोहे का मूसल था!", gap=G),
        dict(id="m15", text="डरकर लड़के, उसे राजा के पास ले गए।"),
        dict(id="m16", text="राजा ने सोचा: मूसल ही नहीं बचेगा, तो श्राप भी पूरा नहीं होगा।"),
        dict(id="m17", text="उन्होंने मूसल को घिसकर चूरा बनवाया, और समुद्र में फेंक दिया।"),
        dict(id="m18", text="बस एक छोटा सा टुकड़ा बचा, उसे भी समुद्र में फेंक दिया।", gap=G),
        dict(id="m19", text="सबको लगा, श्राप खत्म हो गया।"),
        dict(id="m20", text="पर लहरें वो लोहे का चूरा, वापस किनारे पर ले आईं।"),
        dict(id="m21", text="और वहाँ वो चूरा, लंबी नुकीली घास बनकर उग आया।", gap=G),
        dict(id="m22", text="सालों बाद, उसी किनारे पर कृष्ण के वंश के लोग आपस में लड़ पड़े।"),
        dict(id="m23", text="उन्होंने वही घास उखाड़ी, और हाथ में आते ही घास, लोहे के डंडे बन गई।"),
        dict(id="m24", text="भाई ने भाई को मारा, और पूरा वंश खत्म हो गया।", gap=G),
        dict(id="m25", text="और वो छोटा सा टुकड़ा? उसे एक मछली निगल गई थी।"),
        dict(id="m26", text="मछुआरों ने वो मछली पकड़ी, और उसके पेट से वही लोहा निकला।"),
        dict(id="m27", text="एक शिकारी ने उस लोहे से, अपने तीर की नोक बनाई।", gap=G),
        dict(id="m28", text="एक दिन कृष्ण, एक पेड़ के नीचे बैठे थे।"),
        dict(id="m29", text="दूर से शिकारी को, उनका पैर हिरन जैसा लगा।"),
        dict(id="m30", text="उसने तीर चलाया, और वही तीर कृष्ण के पैर में लगा।", gap=G),
        dict(id="m31", text="शिकारी रोने लगा, पर कृष्ण बोले: डरो मत, ये मेरी ही इच्छा थी।", gap=G),
        dict(id="m32", text="तो गलती किसकी थी: मज़ाक करने वाले लड़कों की, या श्राप देने वाले ऋषियों की? कमेंट में बताओ।"),
    ],
}

_SOURCES = ["Bhagavata Purana 11.1, 11.30", "Mahabharata, Mausala Parva 1-4"]
METADATA = {
    "hi": dict(
        title="Krishna ko laga teer ek mazaak se paida hua tha?",
        caption="Krishna ke pair mein jo teer laga, woh ek mazaak se paida hua tha 😳\n\n"
                "Krishna ke bete Samba ko dost aurat ke kapde pehnaakar rishiyon ke paas le gaye: 'bataiye, iske pet "
                "mein beta hai ya beti?' Rishiyon ne shraap diya: yeh ek lohe ka musal paida karega. Aur sach mein "
                "musal nikla. Raja ne use ghiskar samudra mein phenk diya, par wahi lohe ka choora ghaas bankar uga, "
                "aur aakhri tukda ek machhli ke pet se shikari ke teer ki nok bana.\n\n"
                "Galti kiski thi: ladkon ki ya rishiyon ki? Comment mein batao 👇",
        yt_title="Krishna Ko Laga Teer Ek Mazaak Se Paida Hua Tha? 😳 | Samba Aur Lohe Ka Musal",
        yt_description="Dwarka mein Krishna ke bete Samba aur uske doston ne rishiyon ka mazaak udaya: Samba ko "
                       "garbhvati aurat bana kar poocha, 'iske pet mein beta hai ya beti?' Rishiyon ne shraap diya: "
                       "yeh ek lohe ka musal paida karega, jo tumhare poore vansh ko khatam kar dega. Kapda khola, "
                       "toh sach mein musal tha. Raja ne use ghiskar choora banwaya aur samudra mein phenk diya. Par "
                       "lehrein choora waapas kinaare par le aayin, aur woh nukeeli ghaas bankar uga. Saalon baad "
                       "Yaduvanshi aapas mein lade, aur wahi ghaas haath mein lohe ke dande ban gayi. Musal ka aakhri "
                       "tukda ek machhli ne nigla, aur ek shikari ne usse apne teer ki nok banayi. Wahi teer Krishna "
                       "ke pair mein laga. Krishna bole: daro mat, yeh meri hi ichchha thi.",
        hashtags=["#krishna", "#samba", "#bhagavatpuran", "#mythology", "#hindu"],
        pinned_comment="Galti kiski thi: mazaak karne wale ladkon ki ya shraap dene wale rishiyon ki? 👇",
        sources=_SOURCES),
}

USED_ASSETS, CREDITS_FILES = [], []      # everything in this video is drawn in code


def draw(cr, t, tl):
    import scenes_samba_musal as S
    S.draw(cr, t, tl)


def sfx(tl):
    import scenes_samba_musal as S
    return S.sfx(tl)
