import streamlit as st

st.set_page_config(
    page_title="Questionnaire sur les corticoïdes",
    page_icon="🩺",
    layout="centered"
)

st.title("🩺 Questionnaire sur les corticoïdes")
st.markdown("### استبيان حول الكورتيكويدات")
st.caption("Chaque question renseignée = 1 point. Note maximale : 19/19.")
st.info(
    "Ce questionnaire mesure le taux de complétion : il n'y a pas de bonnes ou de mauvaises "
    "réponses. Les réponses restent dans cette session Streamlit."
)

# Les questions et choix reprennent le questionnaire fourni.
questions = [
    {
        "id": 1, "section": "I. Données sociodémographiques",
        "fr": "Âge", "ar": "العمر",
        "options": ["Moins de 15 ans | أقل من 15 سنة", "15–20 ans | 15–20 سنة",
                    "21–25 ans | 21–25 سنة", "26–30 ans | 26–30 سنة",
                    "Plus de 30 ans | أكثر من 30 سنة"],
        "multi": False
    },
    {
        "id": 2, "section": "I. Données sociodémographiques",
        "fr": "Niveau d’instruction", "ar": "المستوى الدراسي",
        "options": ["Non scolarisée | غير متمدرسة", "Primaire | ابتدائي",
                    "Secondaire | ثانوي", "Universitaire | جامعي"],
        "multi": False
    },
    {
        "id": 3, "section": "I. Données sociodémographiques",
        "fr": "Situation matrimoniale", "ar": "الحالة الاجتماعية",
        "options": ["Célibataire | عزباء", "Mariée | متزوجة",
                    "Divorcée | مطلقة", "Veuve | أرملة"],
        "multi": False
    },
    {
        "id": 4, "section": "II. Connaissances sur les corticoïdes",
        "fr": "Avez-vous déjà entendu parler des corticoïdes ?",
        "ar": "هل سبق أن سمعتِ عن الكورتيكويدات (الكورتيزون)؟",
        "options": ["Oui | نعم", "Non | لا"], "multi": False
    },
    {
        "id": 5, "section": "II. Connaissances sur les corticoïdes",
        "fr": "Savez-vous ce qu’est un corticoïde ?",
        "ar": "هل تعرفين ما هو الكورتيكويد؟",
        "options": ["Oui | نعم", "Non | لا"], "multi": False
    },
    {
        "id": 6, "section": "II. Connaissances sur les corticoïdes",
        "fr": "Selon vous, les corticoïdes sont utilisés pour :",
        "ar": "في رأيك، تستعمل الكورتيكويدات من أجل:",
        "options": ["Traiter les maladies de la peau | علاج أمراض الجلد",
                    "Éclaircir la peau | تفتيح البشرة",
                    "Traiter les allergies | علاج الحساسية",
                    "Je ne sais pas | لا أعرف"],
        "multi": True
    },
    {
        "id": 7, "section": "II. Connaissances sur les corticoïdes",
        "fr": "Savez-vous que les corticoïdes peuvent provoquer des effets secondaires ?",
        "ar": "هل تعلمين أن الكورتيكويدات قد تسبب آثاراً جانبية؟",
        "options": ["Oui | نعم", "Non | لا"], "multi": False
    },
    {
        "id": 8, "section": "II. Connaissances sur les corticoïdes",
        "fr": "Quels effets secondaires connaissez-vous ?",
        "ar": "ما هي الآثار الجانبية التي تعرفينها؟",
        "options": ["Acné | حب الشباب", "Taches noires | بقع سوداء",
                    "Amincissement de la peau | ترقق الجلد",
                    "Infections cutanées | التهابات جلدية",
                    "Vergetures | علامات التمدد", "Je ne sais pas | لا أعرف"],
        "multi": True
    },
    {
        "id": 9, "section": "III. Utilisation des corticoïdes",
        "fr": "Avez-vous déjà utilisé des produits contenant des corticoïdes ?",
        "ar": "هل سبق أن استعملتِ منتجات تحتوي على الكورتيكويدات؟",
        "options": ["Oui | نعم", "Non | لا"], "multi": False
    },
    {
        "id": 10, "section": "III. Utilisation des corticoïdes",
        "fr": "Si oui, pour quelle raison ? (Si non, choisissez « Non applicable ».)",
        "ar": "إذا كان الجواب نعم، فلأي سبب؟ (إذا كان لا، اختاري «لا ينطبق».)",
        "options": ["Traitement dermatologique | علاج جلدي",
                    "Dépigmentation / éclaircissement | إزالة التصبغ / التفتيح",
                    "Acné | حب الشباب", "Allergie | حساسية",
                    "Autre | أخرى", "Non applicable | لا ينطبق"],
        "multi": True
    },
    {
        "id": 11, "section": "III. Utilisation des corticoïdes",
        "fr": "Qui vous a conseillé ces produits ?",
        "ar": "من نصحك بهذه المنتجات؟",
        "options": ["Médecin | طبيب", "Pharmacien | صيدلاني",
                    "Famille / amis | العائلة / الأصدقاء",
                    "Réseaux sociaux | مواقع التواصل الاجتماعي",
                    "Autre | آخر", "Non applicable | لا ينطبق"],
        "multi": True
    },
    {
        "id": 12, "section": "III. Utilisation des corticoïdes",
        "fr": "Utilisez-vous ces produits avec prescription médicale ?",
        "ar": "هل تستعملين هذه المنتجات بوصفة طبية؟",
        "options": ["Toujours | دائماً", "Parfois | أحياناً",
                    "Jamais | أبداً", "Non applicable | لا ينطبق"],
        "multi": False
    },
    {
        "id": 13, "section": "III. Utilisation des corticoïdes",
        "fr": "Pendant combien de temps avez-vous utilisé ces produits ?",
        "ar": "كم دامت مدة استعمالك لهذه المنتجات؟",
        "options": ["Moins d’un mois | أقل من شهر", "1–6 mois | 1–6 أشهر",
                    "Plus de 6 mois | أكثر من 6 أشهر",
                    "Non applicable | لا ينطبق"],
        "multi": False
    },
    {
        "id": 14, "section": "IV. Effets secondaires observés",
        "fr": "Avez-vous déjà présenté des complications après utilisation des corticoïdes ?",
        "ar": "هل ظهرت عليك مضاعفات بعد استعمال الكورتيكويدات؟",
        "options": ["Oui | نعم", "Non | لا"], "multi": False
    },
    {
        "id": 15, "section": "IV. Effets secondaires observés",
        "fr": "Si oui, lesquelles ? (Si non, choisissez « Non applicable ».)",
        "ar": "إذا كان الجواب نعم، فما هي؟ (إذا كان لا، اختاري «لا ينطبق».)",
        "options": ["Acné | حب الشباب", "Taches pigmentaires | بقع صباغية",
                    "Rougeurs | احمرار", "Vergetures | علامات التمدد",
                    "Infections cutanées | التهابات جلدية",
                    "Autres | أخرى", "Non applicable | لا ينطبق"],
        "multi": True
    },
    {
        "id": 16, "section": "IV. Effets secondaires observés",
        "fr": "Avez-vous consulté un médecin après l’apparition de ces complications ?",
        "ar": "هل استشرتِ طبيباً بعد ظهور هذه المضاعفات؟",
        "options": ["Oui | نعم", "Non | لا", "Non applicable | لا ينطبق"],
        "multi": False
    },
    {
        "id": 17, "section": "V. Prévention et sensibilisation",
        "fr": "Pensez-vous que les corticoïdes peuvent être dangereux lorsqu’ils sont mal utilisés ?",
        "ar": "هل تعتقدين أن الكورتيكويدات قد تكون خطيرة عند سوء استعمالها؟",
        "options": ["Oui | نعم", "Non | لا", "Je ne sais pas | لا أعرف"],
        "multi": False
    },
    {
        "id": 18, "section": "V. Prévention et sensibilisation",
        "fr": "Souhaitez-vous recevoir plus d’informations sur les risques des corticoïdes ?",
        "ar": "هل ترغبين في الحصول على مزيد من المعلومات حول مخاطر الكورتيكويدات؟",
        "options": ["Oui | نعم", "Non | لا"], "multi": False
    },
    {
        "id": 19, "section": "V. Prévention et sensibilisation",
        "fr": "Selon vous, que faudrait-il améliorer ?",
        "ar": "في رأيك، ما الذي ينبغي تحسينه؟",
        "options": ["Sensibilisation de la population | توعية السكان",
                    "Contrôle de la vente sans ordonnance | مراقبة البيع بدون وصفة طبية",
                    "Information sur les effets secondaires | المعلومات حول الآثار الجانبية",
                    "Consultation dermatologique | الاستشارة الجلدية",
                    "Autre | أخرى"],
        "multi": True
    },
]

if "answers" not in st.session_state:
    st.session_state.answers = {}

sections = []
for q in questions:
    if q["section"] not in sections:
        sections.append(q["section"])

with st.form("questionnaire_form"):
    for section in sections:
        st.header(section)
        for q in [item for item in questions if item["section"] == section]:
            st.markdown(f"**{q['id']}. {q['fr']}**")
            st.markdown(f"<div dir='rtl' style='text-align:right;color:#666'>{q['ar']}</div>",
                        unsafe_allow_html=True)
            key = f"q_{q['id']}"
            if q["multi"]:
                value = st.multiselect(
                    "Choisissez une ou plusieurs réponses",
                    q["options"], key=key, label_visibility="collapsed"
                )
            else:
                value = st.radio(
                    "Choisissez une réponse",
                    q["options"], key=key, index=None,
                    label_visibility="collapsed"
                )
            st.session_state.answers[q["id"]] = value
            st.divider()

    submitted = st.form_submit_button("Terminer et calculer ma note", type="primary",
                                      use_container_width=True)

if submitted:
    answered = 0
    unanswered = []
    for q in questions:
        val = st.session_state.get(f"q_{q['id']}")
        has_answer = bool(val) if isinstance(val, list) else val is not None
        if has_answer:
            answered += 1
        else:
            unanswered.append(q["id"])

    st.subheader("📊 Résultat final")
    st.metric("Votre note", f"{answered}/19", f"{answered / 19 * 100:.1f}%")
    st.progress(answered / 19)
    st.write(f"Questions renseignées : **{answered} sur 19**")
    if unanswered:
        st.warning("Questions non renseignées : " + ", ".join(map(str, unanswered)))
    else:
        st.success("Bravo ! Les 19 questions sont renseignées.")

    with st.expander("Voir le récapitulatif de vos réponses"):
        for q in questions:
            val = st.session_state.get(f"q_{q['id']}")
            if isinstance(val, list):
                display = " ; ".join(val) if val else "Non renseignée"
            else:
                display = val if val else "Non renseignée"
            st.markdown(f"**{q['id']}. {q['fr']}**  \n{display}")

    st.caption("La note indique uniquement le nombre de questions renseignées, pas le niveau de connaissance médicale.")

if st.button("🔄 Recommencer le questionnaire", use_container_width=True):
    for q in questions:
        st.session_state.pop(f"q_{q['id']}", None)
    st.session_state.answers = {}
    st.rerun()
