/**
 * Bilingual English / Hindi dictionary and DOM translation helper for PranaGrid.
 */
export const TRANSLATIONS = {
  en: {
    subtitle: "Urban Air Quality & Micro-Climate Action Assistant",
    langToggle: "हिन्दी",
    themeToggle: "Theme",
    contrastToggle: "High Contrast",
    plannerTitle: "1. Personalized Smog Action Engine",
    cityLabel: "City / Neighborhood",
    zoneLabel: "Micro-Zone Type",
    householdLabel: "Household Profile",
    commuteLabel: "Primary Commute",
    homeLabel: "Home Setup",
    generateBtn: "Generate Action Plan",
    generatingBtn: "Generating Plan...",
    curveTitle: "2. 24-Hour Thermal Inversion Smog Curve",
    simTitle: "3. Live Direct Impact Simulator",
    commuteTitle: "4. Commute Exposure & Room CADR Calculator",
    calcBtn: "Recalculate",
  },
  hi: {
    subtitle: "शहरी वायु गुणवत्ता और माइक्रो-क्लाइमेट एक्शन असिस्टेंट",
    langToggle: "English",
    themeToggle: "थीम",
    contrastToggle: "हाई कंट्रास्ट",
    plannerTitle: "1. व्यक्तिगत स्मॉग एक्शन इंजन",
    cityLabel: "शहर / मोहल्ला",
    zoneLabel: "ज़ोन प्रकार",
    householdLabel: "परिवार की स्थिति",
    commuteLabel: "मुख्य यात्रा माध्यम",
    homeLabel: "घर का सेटअप",
    generateBtn: "एक्शन प्लान बनाएं",
    generatingBtn: "प्लान तैयार हो रहा है...",
    curveTitle: "2. 24-घंटे थर्मल इनवर्जन स्मॉग ग्राफ़",
    simTitle: "3. लाइव डायरेक्ट इम्पैक्ट सिम्युलेटर",
    commuteTitle: "4. कम्यूट एक्सपोज़र और रूम CADR कैलकुलेटर",
    calcBtn: "दोबारा गणना करें",
  },
};

/**
 * Apply translations to all elements carrying data-i18n attributes.
 * @param {"en"|"hi"} lang
 */
export function applyTranslations(lang) {
  const dict = TRANSLATIONS[lang] || TRANSLATIONS.en;
  document.documentElement.lang = lang;
  document.querySelectorAll("[data-i18n]").forEach((node) => {
    const key = node.getAttribute("data-i18n");
    if (key && dict[key]) {
      node.textContent = dict[key];
    }
  });
}
