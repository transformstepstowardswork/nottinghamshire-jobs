(function () {
  'use strict';

  const DEFAULT_LOCALE = 'en';
  const TRADITIONAL_CHINESE_LOCALE = 'zh-Hant';

  const COPY = {
    en: {
      'meta.jobsDescription': 'Search current paid vacancies from local councils, NHS organisations, universities, schools, academy trusts, charities and voluntary/community organisations.',
      'meta.jobsTitle': 'Transform Jobs | Local jobs and support | Transform Training',
      'meta.supportDescription': 'Support from Transform Training to help you build confidence, develop skills and move forward.',
      'meta.supportTitle': 'Get support | Transform Jobs | Transform Training',
      'brand.aria': 'Transform Jobs by Transform Training',
      'brand.byTransform': 'by Transform Training',
      'language.selector': 'Language selector',
      'language.label': 'Language:',
      'nav.main': 'Main navigation',
      'nav.skip': 'Skip to main content',
      'nav.jobs': 'Jobs',
      'nav.support': 'Get support',
      'nav.articles': 'Articles',
      'nav.activities': 'Activities',
      'footer.nav': 'Transform Training information',
      'jobs.eyebrow': 'Current local opportunities',
      'jobs.title': 'Find a job in Nottinghamshire',
      'jobs.lede': 'Search recently checked vacancies from local councils, NHS organisations, universities, schools, charities and community organisations.',
      'jobs.currentVacancies': 'current vacancies',
      'jobs.lastChecked': 'Last checked',
      'jobs.supportNudgeTitle': 'Need a bit more help with your job search?',
      'jobs.supportNudgeBody': 'Transform Training can support people who want help taking their next step.',
      'jobs.seeSupport': 'See support',
      'jobs.guidance': 'This list is checked regularly by Transform Training. Short summaries help you understand the role, but always read the employer’s official advert before applying because vacancies can close early or change.',
      'jobs.searchSection': 'Search and filter jobs',
      'jobs.searchLegend': 'Search and filter jobs',
      'jobs.searchLabel': 'Search job title or keyword',
      'jobs.searchPlaceholder': 'Search job title, organisation or keyword',
      'jobs.filters': 'Filters',
      'jobs.sort': 'Sort',
      'jobs.sortClosingSoonest': 'Closing soonest',
      'jobs.sortOrganisation': 'Organisation A–Z',
      'jobs.sortTitle': 'Job title A–Z',
      'jobs.sortClosingLatest': 'Closing latest',
      'jobs.narrowList': 'Narrow the list',
      'jobs.clearFilters': 'Clear filters',
      'jobs.jobArea': 'Job area',
      'jobs.allJobAreas': 'All job areas',
      'jobs.location': 'Location',
      'jobs.allLocations': 'All locations',
      'jobs.workPattern': 'Work pattern',
      'jobs.anyWorkPattern': 'Any work pattern',
      'jobs.organisation': 'Organisation',
      'jobs.allOrganisations': 'All organisations',
      'jobs.resultsDescription': 'Showing current vacancies from the latest checked list.',
      'jobs.reset': 'Reset search & filters',
      'jobs.pagination': 'Job results pages',
      'jobs.previousPage': 'Previous',
      'jobs.nextPage': 'Next',
      'footer.title': 'Transform Training',
      'footer.copy': 'Practical support to help people build confidence, develop skills and move forward.',
      'footer.official': 'Official website',
      'footer.support': 'Get job-search support',
      'footer.terms': 'Terms & Privacy',
      'footer.legalUpdate': 'This job list is updated regularly by Transform Training. Vacancies can close early or be withdrawn, so always check the employer’s official advert before applying.',
      'footer.legalRegistration': 'Transform Training Ltd is a company limited by guarantee registered in England and Wales, company number 08929034, and a registered charity in England and Wales, charity number 1158831.',
      'support.eyebrow': 'Support from Transform Training',
      'support.title': 'Support to help you move forward',
      'support.lede': 'Everyone’s situation is different. We’ll work with you to understand what you need and help you take your next step.',
      'support.pathwaysIntro': 'We currently offer two support pathways.',
      'support.pathwaysTitle': 'Support for your next step',
      'support.pathwaysLabel': 'Support pathways',
      'support.youthLabel': 'Young people',
      'support.youthTitle': 'If you are aged 18–24',
      'support.youthBody': 'You can receive ongoing one-to-one support alongside group sessions designed around the needs of young people.',
      'support.youthActivities': 'Sessions can help you build confidence, improve wellbeing and communication, recognise your strengths, set goals and plan your next steps.',
      'support.youthOutcome': 'The aim is to help you move towards employment, education or training.',
      'support.adultLabel': 'Adults',
      'support.adultTitle': 'If you are aged 25 or over',
      'support.adultBody': 'You can receive ongoing one-to-one employability support alongside practical group training.',
      'support.adultOptions': 'Support can include:',
      'support.adultCVs': 'CVs and job applications',
      'support.adultInterviews': 'interview preparation',
      'support.adultJobSearch': 'job searching',
      'support.adultSkills': 'workplace skills',
      'support.adultConfidence': 'confidence building',
      'support.adultExperience': 'building UK work experience',
      'support.adultOutcome': 'The focus is on helping you strengthen your job search and make realistic progress towards employment.',
      'support.extraTitle': 'Extra support when you need it',
      'support.extraBody': 'For both pathways, we can also provide individual help when a particular opportunity comes up.',
      'support.extraExamples': 'This can include one-to-one CV or application coaching and a practice interview to help you prepare for a real interview.',
      'support.startTitle': 'How support begins',
      'support.startBody': 'Tell us what you need through our enquiry form. We can discuss which support might be right for you. Sending an enquiry does not enrol you in a programme.',
      'support.startRegistration': 'For Steps Towards Work, staff will explain the funded programme face to face, check eligibility and complete the required signed application before registration.',
      'support.previewTitle': 'Meet My Next Step',
      'support.previewCaption': 'A scene from Maya’s fictional story.',
      'support.previewImageAlt': 'A scene from Maya’s fictional My Next Step story, recalling how she welcomed visitors at a community hall.',
      'support.previewBody': 'Explore a fictional interactive story about finding strengths in everyday experiences, preparing for opportunities and staying connected with a support worker between sessions.',
      'support.previewAccess': 'The public previews are open to everyone. The real My Next Step app is only available to people enrolled in Steps Towards Work; a newsletter subscription or enquiry does not grant access.',
      'support.previewAction': 'Explore the story (new tab)',
      'support.previewUrl': 'demos/my-next-step-en.html',
      'support.previewDisclaimer': 'These are scripted demonstrations, not the live app. Nothing you enter in the preview is sent to Transform Training or saved to a server.',
      'support.enquiryTitle': 'Interested in getting support?',
      'support.enquiryBody': 'Tell us a little about yourself and how we can contact you. A member of the Transform Training team can then get in touch with you to discuss what support may be suitable.',
      'support.enquiryAction': 'Ask about support',
      'support.enquiryNote': 'Submitting the enquiry form asks Transform Training to contact you. It does not automatically enrol you in a programme.',
      'support.privacyTitle': 'Your contact details are not collected on Transform Jobs.',
      'support.privacyBody': 'The button opens Transform Training’s enquiry form in a new tab, where you can choose to leave your details.'
    },
    'zh-Hant': {
      'meta.jobsDescription': '搜尋來自地方議會、國民保健服務、院校、學校、學院信託、慈善機構及志願／社區組織的現有有薪職位。',
      'meta.jobsTitle': 'Transform Jobs｜諾定咸郡職位與支援｜Transform Training',
      'meta.supportDescription': 'Transform Training 提供支援，協助你建立信心、發展技能並繼續前行。',
      'meta.supportTitle': '求職支援｜Transform Jobs｜Transform Training',
      'brand.aria': 'Transform Jobs，由 Transform Training 提供',
      'brand.byTransform': '由 Transform Training 提供',
      'language.selector': '語言選擇',
      'language.label': '語言：',
      'nav.main': '主要導覽',
      'nav.skip': '跳至主要內容',
      'nav.jobs': '職位',
      'nav.support': '獲取支援',
      'nav.articles': '文章',
      'nav.activities': '活動',
      'footer.nav': 'Transform Training 資訊',
      'jobs.eyebrow': '本地最新機會',
      'jobs.title': '在諾定咸郡尋找工作',
      'jobs.lede': '搜尋來自地方議會、國民保健服務、院校、學校、慈善機構及社區組織的近期核實職位。',
      'jobs.currentVacancies': '個現有職位',
      'jobs.lastChecked': '最近檢查',
      'jobs.supportNudgeTitle': '需要更多求職協助？',
      'jobs.supportNudgeBody': 'Transform Training 可以支援希望踏出下一步的人士。',
      'jobs.seeSupport': '查看支援',
      'jobs.guidance': 'Transform Training 定期檢查這份清單。簡短摘要有助你了解職位，但申請前請務必閱讀僱主的官方招聘廣告，因為職位可能提早截止或有所更改。',
      'jobs.searchSection': '搜尋及篩選職位',
      'jobs.searchLegend': '搜尋及篩選職位',
      'jobs.searchLabel': '搜尋職位名稱或關鍵字',
      'jobs.searchPlaceholder': '搜尋職位名稱、機構或關鍵字',
      'jobs.filters': '篩選',
      'jobs.sort': '排序',
      'jobs.sortClosingSoonest': '最先截止',
      'jobs.sortOrganisation': '機構 A–Z',
      'jobs.sortTitle': '職位名稱 A–Z',
      'jobs.sortClosingLatest': '最遲截止',
      'jobs.narrowList': '縮小清單',
      'jobs.clearFilters': '清除篩選',
      'jobs.jobArea': '職位類別',
      'jobs.allJobAreas': '所有職位類別',
      'jobs.location': '地點',
      'jobs.allLocations': '所有地點',
      'jobs.workPattern': '工作模式',
      'jobs.anyWorkPattern': '任何工作模式',
      'jobs.organisation': '機構',
      'jobs.allOrganisations': '所有機構',
      'jobs.resultsDescription': '顯示最新檢查清單中的現有職位。',
      'jobs.reset': '重設搜尋及篩選',
      'jobs.pagination': '職位搜尋結果分頁',
      'jobs.previousPage': '上一頁',
      'jobs.nextPage': '下一頁',
      'footer.title': 'Transform Training',
      'footer.copy': '實際支援，協助人們建立信心、發展技能並繼續前行。',
      'footer.official': '官方網站',
      'footer.support': '獲取求職支援',
      'footer.terms': '條款及私隱',
      'footer.legalUpdate': '這份職位清單由 Transform Training 定期更新。職位可能提早截止或被撤回，因此申請前請務必查看僱主的官方招聘廣告。',
      'footer.legalRegistration': 'Transform Training Ltd 是一家在英格蘭及威爾斯註冊的擔保有限公司，註冊公司編號 08929034，亦是英格蘭及威爾斯的註冊慈善機構，慈善編號 1158831。',
      'support.eyebrow': 'Transform Training 提供的支援',
      'support.title': '陪你踏出下一步',
      'support.lede': '每個人的情況都不同。我們會與你了解需要，陪你一步一步踏出下一步。',
      'support.pathwaysIntro': '我們目前提供兩類支援。',
      'support.pathwaysTitle': '助你踏出下一步的支援',
      'support.pathwaysLabel': '支援類別',
      'support.youthLabel': '青年',
      'support.youthTitle': '如果你年齡介乎 18 至 24 歲',
      'support.youthBody': '你可以獲得持續的一對一支援，並參加按青年需要設計的小組活動。',
      'support.youthActivities': '這些活動可以幫你建立信心、改善身心健康和溝通能力、認識自己的長處、訂立目標，並規劃下一步。',
      'support.youthOutcome': '我們希望幫你逐步走向就業、升學或培訓。',
      'support.adultLabel': '成年人',
      'support.adultTitle': '如果你已年滿 25 歲',
      'support.adultBody': '你可以獲得持續的一對一就業支援，並參加實用的小組培訓。',
      'support.adultOptions': '支援可包括以下內容：',
      'support.adultCVs': '撰寫履歷及申請職位',
      'support.adultInterviews': '準備面試',
      'support.adultJobSearch': '尋找工作',
      'support.adultSkills': '培養職場技能',
      'support.adultConfidence': '建立信心',
      'support.adultExperience': '累積在英國的工作經驗',
      'support.adultOutcome': '我們會着重幫你提升求職能力，一步一步朝着就業目標前進。',
      'support.extraTitle': '有需要時可獲額外支援',
      'support.extraBody': '不論你接受哪一類支援，遇到合適的機會時，我們也可以按你的情況提供個別協助。',
      'support.extraExamples': '我們可以一對一指導你撰寫履歷或填寫申請，亦可安排模擬面試，助你為正式面試做好準備。',
      'support.startTitle': '怎樣開始接受支援',
      'support.startBody': '你可以透過查詢表格告訴我們需要甚麼協助。我們會與你了解情況，討論適合的支援。提交查詢並不代表已正式參加任何計劃。',
      'support.startRegistration': '如希望參加 Steps Towards Work，工作員會安排面對面介紹資助計劃、核實參加資格，並在正式登記前完成所需的簽署申請表。',
      'support.previewTitle': '認識 My Next Step',
      'support.previewCaption': 'Maya 虛構故事中的一個場景。',
      'support.previewImageAlt': 'Maya 的 My Next Step 虛構故事場景，回想她在社區會堂迎接訪客的經歷。',
      'support.previewBody': '透過一段虛構的互動故事，看看如何從日常經歷重新認識自己的能力、為機會作準備，以及在兩次面談之間繼續與工作員保持連繫。',
      'support.previewAccess': '任何人都可以觀看公開示範。但真正的 My Next Step 應用程式只供已加入 Steps Towards Work 的參加者使用；訂閱電郵或提交查詢不會自動取得使用權限。',
      'support.previewAction': '觀看互動故事（新分頁）',
      'support.previewUrl': 'demos/my-next-step-zh-hant.html',
      'support.previewDisclaimer': '這是預設情境的互動示範，不是真正的應用程式。示範中的輸入不會傳送給 Transform Training，也不會儲存在伺服器。',
      'support.enquiryTitle': '想了解可以獲得哪些支援？',
      'support.enquiryBody': '請簡單介紹你的情況，並告訴我們如何聯絡你。Transform Training 的工作員可以聯絡你，一起討論哪些支援適合你。',
      'support.enquiryAction': '查詢支援服務',
      'support.enquiryNote': '提交查詢表格後，Transform Training 便知道你希望我們聯絡你。提交表格不會自動報名參加任何計劃。',
      'support.privacyTitle': 'Transform Jobs 不會收集你的聯絡資料。',
      'support.privacyBody': '按鈕會在新分頁開啟 Transform Training 的查詢表格，你可以自行選擇是否留下聯絡資料。'
    }
  };

  const ATTRIBUTE_COPY = {
    'data-i18n-aria-label': 'aria-label',
    'data-i18n-alt': 'alt',
    'data-i18n-href': 'href',
    'data-i18n-placeholder': 'placeholder',
    'data-i18n-content': 'content'
  };

  function normalizeLocale(value) {
    return String(value ?? '').trim().toLowerCase() === 'zh-hant'
      ? TRADITIONAL_CHINESE_LOCALE
      : DEFAULT_LOCALE;
  }

  function localeFromSearch(search) {
    return normalizeLocale(new URLSearchParams(String(search ?? '')).get('lang'));
  }

  function localizedUrl(href, locale, baseHref = 'https://example.test/') {
    const url = new URL(href, baseHref);
    const nextLocale = normalizeLocale(locale);
    if (nextLocale === DEFAULT_LOCALE) {
      url.searchParams.delete('lang');
    } else {
      url.searchParams.set('lang', nextLocale);
    }
    return `${url.pathname}${url.search}${url.hash}`;
  }

  function copyFor(locale, key) {
    return COPY[locale]?.[key] ?? COPY[DEFAULT_LOCALE]?.[key] ?? '';
  }

  function applyAttributeCopy(document, locale) {
    Object.entries(ATTRIBUTE_COPY).forEach(([dataAttribute, attribute]) => {
      document.querySelectorAll(`[${dataAttribute}]`).forEach((element) => {
        const value = copyFor(locale, element.getAttribute(dataAttribute));
        if (value) {
          element.setAttribute(attribute, value);
        }
      });
    });
  }

  function applyLocale(document, window, locale = document.documentElement.dataset.contentLocale || localeFromSearch(window.location.search)) {
    const activeLocale = normalizeLocale(locale);
    document.documentElement.setAttribute('lang', activeLocale);
    document.documentElement.setAttribute('data-locale', activeLocale);

    document.querySelectorAll('[data-i18n]').forEach((element) => {
      const value = copyFor(activeLocale, element.getAttribute('data-i18n'));
      if (value) {
        element.textContent = value;
      }
    });
    applyAttributeCopy(document, activeLocale);

    const currentUrl = new URL(window.location.href);
    document.querySelectorAll('[data-locale-link]').forEach((link) => {
      const href = link.getAttribute('href');
      if (!href) {
        return;
      }
      const target = new URL(href, currentUrl);
      if (target.origin === currentUrl.origin) {
        link.setAttribute('href', localizedUrl(href, activeLocale, currentUrl.href));
      }
    });

    document.querySelectorAll('[data-section-link]').forEach((link) => {
      const section = link.getAttribute('data-section-link');
      const base = document.documentElement.dataset.siteBase || new URL('.', window.location.href).pathname;
      link.setAttribute('href', `${base}${section}/${activeLocale === TRADITIONAL_CHINESE_LOCALE ? 'zh-hant/' : ''}`);
    });

    document.querySelectorAll('[data-lang-option]').forEach((link) => {
      const optionLocale = normalizeLocale(link.getAttribute('data-lang-option'));
      const href = link.getAttribute('href') || currentUrl.pathname;
      const section = document.documentElement.dataset.contentSection;
      const base = document.documentElement.dataset.siteBase;
      link.setAttribute('href', link.hasAttribute('data-language-page') ? href : section && base
        ? `${base}${section}/${optionLocale === TRADITIONAL_CHINESE_LOCALE ? 'zh-hant/' : ''}`
        : localizedUrl(href, optionLocale, currentUrl.href));
      if (optionLocale === activeLocale) {
        link.setAttribute('aria-current', 'true');
        link.classList.add('is-current');
      } else {
        link.removeAttribute('aria-current');
        link.classList.remove('is-current');
      }
    });

    return activeLocale;
  }

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
      COPY,
      DEFAULT_LOCALE,
      TRADITIONAL_CHINESE_LOCALE,
      applyLocale,
      copyFor,
      localeFromSearch,
      localizedUrl,
      normalizeLocale
    };
    return;
  }

  applyLocale(document, window);
}());
