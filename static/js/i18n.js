export const STRINGS = {
  en: {
    subtitle: "Urban Air Quality & Micro-Climate Action Assistant",
    secProfile: "1. Your City & Daily Profile",
    secCurve: "2. 24-Hour Thermal Inversion Smog Curve",
    secPlan: "3. Personalized GenAI Smog Action Plan",
    secImpact: "4. Live Direct Impact Simulator",
    secExposure: "5. Commute Exposure & Room CADR Calculator",
    btnGenerate: "Generate Action Plan",
    btnRecalc: "Recalculate",
    statusReady: "Dashboard ready.",
    statusLoading: "Generating personalized action plan...",
  },
  hi: {
    subtitle: "शहरी वायु गुणवत्ता और माइक्रो-क्लाइमेट एक्शन असिस्टेंट",
    secProfile: "1. आपका शहर और दैनिक प्रोफ़ाइल",
    secCurve: "2. 24-घंटे थर्मल इन्वर्शन स्मॉग कर्व",
    secPlan: "3. व्यक्तिगत GenAI स्मॉग एक्शन प्लान",
    secImpact: "4. लाइव डायरेक्ट इम्पैक्ट सिम्युलेटर",
    secExposure: "5. कम्यूट एक्सपोज़र और रूम CADR कैलकुलेटर",
    btnGenerate: "एक्शन प्लान बनाएं",
    btnRecalc: "पुनः गणना करें",
    statusReady: "डैशबोर्ड तैयार है।",
    statusLoading: "व्यक्तिगत एक्शन प्लान तैयार हो रहा है...",
  },
};

export function applyLanguage(lang) {
  const dict = STRINGS[lang] || STRINGS.en;
  document.documentElement.lang = lang;
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.getAttribute("data-i18n");
    if (dict[key]) el.textContent = dict[key];
  });
}
