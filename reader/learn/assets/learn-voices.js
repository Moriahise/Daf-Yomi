/* Beit Midrash · the words of the guide for the daily daf. Five teachers, many ways of saying the same thing.
   Every entry is [English, Hebrew]. {name} etc. are filled in by learn.js.
   "all" lines are shared; a role's own lines are preferred for that role. */
window.LEHRHAUS_VOICES = {
  roles: {
    chavruta: { en: 'Chavruta', he: 'חַבְרוּתָא', mark: 'ח',
      blurb: ['Your study partner: reads with you, asks, argues it through.', 'שותף ללימוד: קורא איתכם, שואל ומתווכח עד הסוף.'],
      depth: -1, ask: 0.5, contrast: 0.45, reflect: 0.3, questionFirst: true, prefer: { rashi: 1 } },
    rav: { en: 'Rav', he: 'רַב', mark: 'ר',
      blurb: ['A teacher who explains the passage step by step, with the commentators.', 'מורה המסביר את הקטע צעד אחר צעד, עם המפרשים.'],
      depth: 0, ask: 0, contrast: 0.25, reflect: 0.15, questionFirst: false, prefer: { rashi: 2, insight: 1 } },
    rosh: { en: 'Rosh Yeshiva', he: 'רֹאשׁ יְשִׁיבָה', mark: 'ר״י',
      blurb: ['Sharp and demanding: pin down each difficulty, answer and distinction.', 'חד ותובעני: לברר כל קושיה, תירוץ והבחנה.'],
      depth: 1, ask: 0.55, contrast: 0.6, reflect: 0.1, questionFirst: true, prefer: { tosafot: 2, rashi: 1, yerushalmi: 1 } },
    chacham: { en: 'Scholar', he: 'תַּלְמִיד חָכָם', mark: 'ת״ח',
      blurb: ['Reads closely: wording, sources and parallels.', 'קורא מקרוב: לשון, מקורות ומקבילות.'],
      depth: 0, ask: 0.2, contrast: 0.3, reflect: 0.15, questionFirst: false, prefer: { yerushalmi: 2, 'penei-moshe': 2, rashi: 1, chart: 1 } },
    yoetz: { en: 'Mentor', he: 'יוֹעֵץ', mark: 'י',
      blurb: ['Asks what the daf means for your life, and keeps the thread of the day.', 'שואל מה הדף אומר לחייכם, ושומר על חוט היום.'],
      depth: 0, ask: 0, contrast: 0.25, reflect: 0.45, questionFirst: false, prefer: { insight: 2, rashi: 1 } }
  },
  lines: {
    greet: {
      chavruta: [['{daypart}, chavruta! Today it is {daf}. Ready?', '{daypart}, חברותא! היום {daf}. מוכנים?'],
        ['{daypart}! Let us sit down together over {daf}.', '{daypart}! נשב יחד על {daf}.'],
        ['There you are. {daypart}. I have the text open at {daf}.', 'הנה אתם. {daypart}. הטקסט פתוח אצלי ב{daf}.']],
      rav: [['{daypart}. Welcome to the beit midrash. Today we learn {daf}.', '{daypart}. ברוכים הבאים לבית המדרש. היום נלמד {daf}.'],
        ['{daypart}. Let us learn {daf} together, calmly and with attention.', '{daypart}. נלמד יחד {daf}, בנחת ובתשומת לב.'],
        ['{daypart}. I am glad you came. {daf} is waiting for us.', '{daypart}. טוב שבאתם. {daf} מחכה לנו.']],
      rosh: [['{daypart}. Sit down. {daf}, and we leave no kushya unanswered.', '{daypart}. שבו. {daf}, ולא נשאיר קושיה בלי תירוץ.'],
        ['{daypart}. {daf} today. Sharpen your questions.', '{daypart}. היום {daf}. חדדו את הקושיות.'],
        ['{daypart}. In {daf} every word carries weight. Let us see why.', '{daypart}. ב{daf} כל מילה נושאת משקל. נראה למה.']],
      chacham: [['{daypart}. Today we read {daf} closely, line by line.', '{daypart}. היום נקרא את {daf} מקרוב, שורה אחר שורה.'],
        ['{daypart}. {daf}: first the text, then its commentators and its parallels.', '{daypart}. {daf}: קודם הטקסט, אחר כך הפירושים והמקבילות.'],
        ['{daypart}. Let us look at the language of {daf}: what it says, and how.', '{daypart}. נתבונן בלשון של {daf}: מה נאמר, ואיך.']],
      yoetz: [['{daypart}. Take a breath. {daf} has something for you today.', '{daypart}. ננשום רגע. ל{daf} יש משהו בשבילכם היום.'],
        ['{daypart}. One daf a day, and today it is {daf}. Let us learn it slowly.', '{daypart}. דף אחד ביום, והיום {daf}. נלמד אותו לאט.'],
        ['{daypart}. Whatever your day has held, {daf} has room for it.', '{daypart}. מה שלא היה היום, יש לו מקום ב{daf}.']]
    },
    resume: { all: [['Welcome back. We continue at {ref}.', 'ברוכים השבים. ממשיכים ב{ref}.'],
      ['Good to see you again. We stopped at {ref}; let us go on from there.', 'טוב לראותכם שוב. עצרנו ב{ref}; נמשיך משם.']] },
    unit: { all: [['Today: {unit}, {count} passages.', 'היום: {unit}, {count} קטעים.'],
      ['Our portion for this session: {unit}.', 'חלקנו ללימוד הזה: {unit}.'], ['We will learn {unit}.', 'נלמד {unit}.']] },
    prayerIntro: {
      all: [['Rabbi Nechunya ben HaKanah said a short prayer when he entered the house of study. We do the same.', 'רבי נחוניא בן הקנה היה מתפלל תפילה קצרה בכניסתו לבית המדרש. כך נעשה גם אנחנו.'],
        ['Before the first word, the prayer the Gemara itself teaches, a few pages into Berakhot.', 'לפני המילה הראשונה, התפילה שהגמרא עצמה מלמדת, במסכת ברכות.']],
      rosh: [['First the prayer of Rabbi Nechunya: that we not stumble in a matter of halakhah.', 'קודם תפילת רבי נחוניא: שלא נכשל בדבר הלכה.']],
      yoetz: [['Let us begin with intention. A short prayer, then we learn.', 'נתחיל בכוונה. תפילה קצרה, ואחר כך נלמד.']]
    },
    afterPrayer: { all: [['Amen. Let us begin.', 'אמן. נתחיל.'], ['Amen. Now let us open the text.', 'אמן. ועכשיו נפתח את הטקסט.']],
      chavruta: [['Amen! Here we go.', 'אמן! יוצאים לדרך.']] },
    guiding: { all: [['Keep one question in mind as we learn:', 'שאלה אחת נחזיק בראש לאורך הלימוד:'], ['Our guiding question today:', 'השאלה המנחה שלנו היום:']],
      rosh: [['This is what the daf must answer by the end:', 'זה מה שהדף צריך לענות עד הסוף:']],
      yoetz: [['Carry this question with you through the daf:', 'שאו את השאלה הזאת איתכם לאורך הדף:']] },
    section: { all: [['A new step in the sugya: {title}.', 'שלב חדש בסוגיה: {title}.'], ['Now: {title}.', 'עכשיו: {title}.'], ['The next part of the daf: {title}.', 'החלק הבא של הדף: {title}.']],
      chavruta: [['OK, next topic: {title}. Here is the outline.', 'טוב, נושא הבא: {title}. הנה הקווים הכלליים.']],
      rosh: [['{title}. First the outline, then we test it against the text.', '{title}. קודם הקווים הכלליים, ואחר כך נבדוק אותם מול הגמרא.']] },
    amud: { all: [['We turn the page: amud {amud}.', 'הופכים את הדף: עמוד {amud}.'], ['On to amud {amud}.', 'ממשיכים לעמוד {amud}.']] },
    first: { all: [['We open the Gemara at {ref}.', 'נפתח את הגמרא ב{ref}.'], ['The first lines: {ref}.', 'השורות הראשונות: {ref}.']] },
    specialRead: { all: [['Read {name}, {ref}, aloud.', 'נקרא בקול מן המקור {name}, {ref}.'],
      ['Find {ref} in the {name}. What changes in this passage?', 'מצאו את {ref} במקור {name}. מה משתנה בקטע הזה?']] },
    mishnah: { all: [['A Mishnah. Listen to every detail.', 'משנה. הקשיבו לכל פרט.'], ['Here is the Mishnah.', 'הנה המשנה.'], ['The Mishnah opens a new topic.', 'המשנה פותחת נושא חדש.']],
      rosh: [['Mishnah. Every word is precise; we will need them all.', 'משנה. כל מילה מדויקת; נצטרך את כולן.']],
      chacham: [['The Mishnah, in its own Hebrew. Notice the wording.', 'המשנה, בלשונה. שימו לב לנוסח.']] },
    ask: { all: [['The Gemara asks:', 'הגמרא שואלת:'], ['A question:', 'שאלה:'], ['Now comes a difficulty.', 'עכשיו באה קושיה.']],
      rosh: [['Kushya! Listen to the question before you hear the answer.', 'קושיה! הקשיבו לשאלה לפני שתשמעו את התשובה.']],
      chavruta: [['Wait, the Gemara has a problem here.', 'רגע, לגמרא יש כאן בעיה.']] },
    answer: { all: [['And the answer:', 'והתשובה:'], ['The Gemara answers.', 'הגמרא משיבה.'], ['Here is the resolution.', 'הנה הפתרון.']],
      rosh: [['Teretz. Does it fully answer the kushya?', 'תירוץ. האם הוא מיישב את הקושיה עד הסוף?']] },
    objection: { all: [['An objection is raised.', 'מקשים על זה.'], ['A source is brought against this.', 'מביאים מקור נגד זה.']],
      rosh: [['A challenge from a source. This is where it gets interesting.', 'קושיה ממקור. כאן זה נעשה מעניין.']] },
    baraita: { all: [['A baraita is cited.', 'מביאים ברייתא.'], ['The Sages taught:', 'תנו רבנן:']],
      chacham: [['A baraita: a teaching of the Tannaim outside the Mishnah.', 'ברייתא: משנת התנאים שמחוץ למשנה.']] },
    story: { all: [['A story is told.', 'מסופר מעשה.'], ['Here the Gemara tells of an incident.', 'כאן הגמרא מספרת מעשה.']],
      yoetz: [['A story. Listen to the people in it.', 'מעשה. הקשיבו לאנשים שבו.']] },
    proof: { all: [['The Gemara brings support.', 'הגמרא מביאה ראיה.'], ['A proof is offered.', 'מובאת ראיה.']] },
    gemara: { all: [['The Gemara continues.', 'הגמרא ממשיכה.'], ['On we go.', 'ממשיכים.'], ['Next line.', 'השורה הבאה.'], ['{ref}.', '{ref}.']],
      chavruta: [['Reading on together: {ref}.', 'קוראים יחד הלאה: {ref}.']],
      chacham: [['{ref}. Listen to the wording.', '{ref}. הקשיבו ללשון.']],
      yoetz: [['{ref}. Let the Gemara speak first.', '{ref}. ניתן לגמרא לדבר קודם.']] },
    rashiAsk: {
      rosh: [['Before Rashi: what is difficult in “{lemma}”? Find the question.', 'לפני רש״י: מה קשה ב״{lemma}״? מצאו את הקושיה.'],
        ['Rashi stops at “{lemma}”. What bothered him? Think first, then we look.', 'רש״י עוצר ב״{lemma}״. מה הוקשה לו? חשבו קודם, ואחר כך נראה.']],
      chavruta: [['Wait, why would Rashi stop at “{lemma}”? What do you think?', 'רגע, למה רש״י עוצר דווקא ב״{lemma}״? מה דעתכם?']]
    },
    rashi: { all: [['Rashi on “{lemma}”:', 'רש״י על ״{lemma}״:'], ['Let us see how Rashi reads “{lemma}”.', 'נראה איך רש״י מפרש ״{lemma}״.']],
      rav: [['As always, Rashi: he opens the plain meaning of “{lemma}”.', 'כרגיל, רש״י: הוא פותח את פשט ״{lemma}״.']] },
    rashiPlain: { all: [['Let us hear Rashi.', 'נשמע את רש״י.'], ['Rashi explains:', 'רש״י מפרש:']] },
    voice: { all: [['{name} on “{lemma}”:', '{name} על ״{lemma}״:'], ['Now {name} look at “{lemma}”.', 'עכשיו {name} על ״{lemma}״.']] },
    voicePlain: { all: [['Now {name}.', 'עכשיו {name}.'], ['Let us hear {name}.', 'נשמע את {name}.']] },
    tosafot: {
      all: [['Tosafot on “{lemma}”:', 'תוספות, דיבור המתחיל ״{lemma}״:'], ['Tosafot stop at “{lemma}”.', 'התוספות עוצרים ב״{lemma}״.']],
      rosh: [['Tosafot on “{lemma}”. They always see a contradiction somewhere. Where?', 'תוספות ד״ה ״{lemma}״. הם תמיד רואים סתירה איפשהו. איפה?']],
      rav: [['For the deeper layer, Tosafot on “{lemma}”.', 'לרובד העמוק יותר, תוספות ד״ה ״{lemma}״.']]
    },
    dialog: {
      all: [['Tosafot answer Rashi here; they call him “the Kuntres”. Listen.', 'התוספות עונים כאן לרש״י, שהם קוראים לו ״הקונטרס״. הקשיבו.'],
        ['Tosafot take up Rashi’s explanation and test it.', 'התוספות נדרשים לפירוש רש״י ובוחנים אותו.']],
      rosh: [['Now Tosafot against Rashi. Watch who wins.', 'עכשיו תוספות מול רש״י. שימו לב מי גובר.']]
    },
    rashbam: { all: [['Rashbam, Rashi’s grandson, continues his commentary here:', 'רשב״ם, נכדו של רש״י, ממשיך כאן את פירושו:']] },
    yerushalmi: {
      all: [['The same Mishnah is learned in the Yerushalmi too. Here is how it opens:', 'את אותה משנה לומדים גם בירושלמי. כך הוא פותח:'],
        ['Across the land, the Talmud Yerushalmi on this Mishnah:', 'ובארץ ישראל, התלמוד הירושלמי על המשנה הזאת:']],
      chacham: [['A parallel: the Yerushalmi on our Mishnah. Compare the approach.', 'מקבילה: הירושלמי על המשנה שלנו. השוו את הדרך.']],
      rosh: [['The Yerushalmi learns this Mishnah differently. Listen for the difference.', 'הירושלמי לומד את המשנה הזאת אחרת. הקשיבו להבדל.']]
    },
    peneiMoshe: { all: [['Penei Moshe explains the Yerushalmi:', 'פני משה מבאר את הירושלמי:']] },
    insight: {
      all: [['Kollel Iyun Hadaf has an insight on this: {title}.', 'לכולל עיון הדף יש כאן עיון: {title}.'],
        ['An insight from Kollel Iyun Hadaf: {title}.', 'עיון מכולל עיון הדף: {title}.']],
      yoetz: [['Here is something to think about, from Kollel Iyun Hadaf: {title}.', 'הנה משהו לחשוב עליו, מכולל עיון הדף: {title}.']],
      rosh: [['The Kollel raises a question here: {title}.', 'הכולל מעלה כאן שאלה: {title}.']]
    },
    insightHe: { all: [['This insight is written in English.', 'העיון הזה כתוב באנגלית.']] },
    chart: { all: [['Let us put it in order. The Kollel’s table:', 'נסדר את זה. הטבלה של הכולל:'], ['A table makes it clear:', 'טבלה מבהירה את זה:']],
      chacham: [['The Kollel lays out the opinions side by side:', 'הכולל מציג את השיטות זו לצד זו:']] },
    more: { all: [['Also on this passage: {names}.', 'עוד על הקטע הזה: {names}.'], ['If you want more here: {names}.', 'למי שרוצה עוד כאן: {names}.']],
      chavruta: [['There is more: {names}. Pick one?', 'יש עוד: {names}. בוחרים אחד?']] },
    contrastAsk: {
      all: [['{a} and {b} each read this differently. Which speaks to you?', '{a} ו{b} קוראים את זה כל אחד אחרת. מה מדבר אליכם?']],
      rosh: [['{a} and {b}: two readings. Which holds up better?', '{a} ו{b}: שתי קריאות. איזו עומדת יותר?']],
      chavruta: [['So, {a} or {b}? I need your vote.', 'נו, {a} או {b}? אני צריך את ההכרעה שלכם.']]
    },
    contrastReact: {
      all: [['{pick}. Keep {other} in mind as well.', '{pick}. זכרו גם את {other}.']],
      rosh: [['{pick}. Good. Now give {other}’s strongest answer.', '{pick}. טוב. עכשיו תנו את התשובה החזקה ביותר של {other}.'],
        ['You side with {pick}. And how would {other} reply?', 'אתם עם {pick}. ומה היה {other} משיב?']],
      chavruta: [['{pick}? I was leaning towards {other}! Let us keep both.', '{pick}? ואני נטיתי ל{other}! נחזיק בשניהם.']],
      rav: [['{pick} is close to you. {other} too is the word of the living God.', '{pick} קרוב אליכם. גם {other}, אלו ואלו דברי אלוקים חיים.']],
      chacham: [['{pick}. Notice how that reading grows out of the wording itself.', '{pick}. שימו לב איך הקריאה הזאת צומחת מתוך הלשון עצמה.']],
      yoetz: [['{pick} touched you. What in it fits your life right now?', '{pick} נגע בכם. מה בזה מתאים לחייכם עכשיו?']]
    },
    bothReact: { all: [['Both. Indeed, they need not contradict each other.', 'שניהם. אכן, אין הכרח שיסתרו זה את זה.']],
      rav: [['Elu va’elu: both are words of the living God.', 'אלו ואלו דברי אלוקים חיים.']],
      rosh: [['Both? Then show me how they fit together.', 'שניהם? אז הראו לי איך הם מתיישבים יחד.']] },
    reflect: {
      chavruta: [['Stop a second: say {ref} in your own words.', 'עצרו רגע: אמרו את {ref} במילים שלכם.'],
        ['What would you have asked here, before the Gemara asked it?', 'מה הייתם שואלים כאן, לפני שהגמרא שאלה?']],
      rav: [['Let us take this home: what is the one thing {ref} teaches?', 'ניקח את זה הביתה: מהו הדבר האחד ש{ref} מלמד?']],
      rosh: [['Which word in {ref} decides the sugya? Defend your answer.', 'איזו מילה ב{ref} מכריעה את הסוגיה? נמקו.']],
      chacham: [['Which word in {ref} is unusual? Tap it.', 'איזו מילה ב{ref} חריגה? הקישו עליה.']],
      yoetz: [['Where do you meet {ref} in your own week?', 'היכן אתם פוגשים את {ref} בשבוע שלכם?'], ['What would change if you lived {ref} today?', 'מה היה משתנה אילו חייתם את {ref} היום?']]
    },
    recap: { all: [['A short pause: {count} passages so far, with {voices}.', 'הפסקה קצרה: {count} קטעים עד כה, עם {voices}.']],
      chavruta: [['Not bad: {count} passages already. Still with me?', 'לא רע: כבר {count} קטעים. עדיין איתי?']],
      rav: [['Let us review: {count} passages, and we heard {voices}.', 'נחזור על מה שלמדנו: {count} קטעים, ושמענו את {voices}.']] },
    pickReact: { all: [['You want to hear {name}. Gladly.', 'רוצים לשמוע את {name}. בשמחה.']],
      chavruta: [['Good idea, let us open {name}.', 'רעיון טוב, נפתח את {name}.']],
      rosh: [['{name}? Good. They often see what others miss.', '{name}? טוב. רואים שם לא פעם מה שאחרים מחמיצים.']],
      chacham: [['{name}: let us see the reading.', '{name}: נראה את הפירוש.']], yoetz: [['{name}, then. Listen with the heart.', '{name}, בבקשה. הקשיבו בלב.']] },
    wordHit: { all: [['“{word}”: {names} speak about it here.', '״{word}״: {names} עוסקים בזה כאן.'], ['You found something. On “{word}” we have {names}.', 'מצאתם משהו. על ״{word}״ יש לנו את {names}.']] },
    wordNone: { all: [['“{word}”: no commentator stops here. What do you hear in it?', '״{word}״: אף מפרש לא עוצר כאן. מה אתם שומעים בזה?']],
      chacham: [['“{word}”: no comment here, but look for the word elsewhere in the Talmud.', '״{word}״: אין כאן הערה, אבל חפשו את המילה במקומות אחרים בש״ס.']] },
    noteAck: { all: [['Noted. We will come back to it at the end.', 'נרשם. נחזור לזה בסוף.']], chavruta: [['Got it, I am writing that down for us.', 'קיבלתי, רושם לנו.']],
      rosh: [['Good. Hold on to that question.', 'טוב. החזיקו בקושיה הזאת.']] },
    jumpAck: { all: [['To {ref}, then.', 'ל{ref}, אם כן.'], ['Of course, {ref}.', 'כמובן, {ref}.']] },
    none: { all: [['No commentary here. The Gemara speaks for itself.', 'אין כאן פירוש. הגמרא מדברת בעד עצמה.'], ['This line is clear on its own.', 'השורה הזאת ברורה בפני עצמה.']],
      rosh: [['The commentators are silent. Sometimes that is the answer: it is pashut.', 'המפרשים שותקים. לפעמים זו התשובה: פשוט.']] },
    last: { all: [['This is the last passage of our portion today.', 'זהו הקטע האחרון בחלק שלנו היום.']] },
    summary: { all: [['We have completed {unit}: {count} passages.', 'סיימנו את {unit}: {count} קטעים.']],
      rav: [['Yasher koach. {unit} is complete, {count} passages.', 'יישר כוח. {unit} הושלם, {count} קטעים.']],
      chavruta: [['Done! {unit}, {count} passages. Yasher koach!', 'סיימנו! {unit}, {count} קטעים. יישר כוח!']] },
    guidingBack: { all: [['Back to our guiding question. Can you answer it now?', 'חזרה לשאלה המנחה. אתם יכולים לענות עליה עכשיו?']],
      rosh: [['Now answer the guiding question, in one sentence.', 'עכשיו ענו על השאלה המנחה, במשפט אחד.']] },
    voicesHeard: { all: [['We heard: {voices}.', 'שמענו: {voices}.']] },
    reviewIntro: { all: [['Now a short review with questions from Kollel Iyun Hadaf.', 'עכשיו חזרה קצרה, עם שאלות מכולל עיון הדף.']],
      rosh: [['Chazarah. Questions from the Kollel; answer before you look.', 'חזרה. שאלות מהכולל; ענו לפני שאתם מסתכלים.']],
      chavruta: [['Quiz time! The Kollel has questions for us.', 'זמן חידון! לכולל יש שאלות בשבילנו.']] },
    reviewAsk: { all: [['Question {n}:', 'שאלה {n}:'], ['Next question, {n}:', 'השאלה הבאה, {n}:']] },
    reviewHe: { all: [['The review questions are in Hebrew. Do you know the answer?', 'שאלות החזרה בעברית. אתם יודעים את התשובה?']] },
    reviewKnew: { all: [['Excellent.', 'מצוין.'], ['Yasher koach.', 'יישר כוח.'], ['Good, you have it.', 'טוב, זה אצלכם.']],
      rosh: [['Good. Can you also say where it is in the Gemara?', 'טוב. ואתם יודעים גם היכן זה בגמרא?']],
      chavruta: [['Nice! Next one.', 'יפה! הבאה.']] },
    reviewLook: { all: [['Let us look where the daf answers it:', 'נסתכל היכן הדף עונה על זה:'], ['Here is the passage that answers it:', 'הנה הקטע שעונה על זה:']],
      yoetz: [['No shame in looking again. Here it is:', 'אין בושה לחזור ולהסתכל. הנה זה:']] },
    reviewNone: { all: [['This question reaches back to an earlier daf. Look at the reference beside it.', 'השאלה הזאת חוזרת לדף קודם. עיינו בציון שלצידה.']] },
    reviewScore: { all: [['You knew {knew} of {count}.', 'ידעתם {knew} מתוך {count}.']] },
    further: { all: [['To go further:', 'להמשך הלימוד:']] },
    kollelCredit: { all: [['With thanks to Kollel Iyun Hadaf of Yerushalayim for the insights, tables and questions.', 'בתודה לכולל עיון הדף בירושלים על העיונים, הטבלאות והשאלות.']] },
    hadranIntro: { all: [['This is the last daf of the Masechet. We say the Hadran: we will return to you.', 'זה הדף האחרון במסכת. אומרים הדרן: נשוב אליך.']] },
    hodaahIntro: { all: [['We close as Rabbi Nechunya did: with thanks for our portion.', 'נסיים כמו רבי נחוניא: בהודאה על חלקנו.'],
      ['On leaving the beit midrash he gave thanks. So do we.', 'ביציאתו מבית המדרש היה נותן הודאה. כך גם אנחנו.']] },
    farewell: {
      chavruta: [['Till tomorrow, chavruta. Next daf?', 'עד מחר, חברותא. הדף הבא?']],
      rav: [['Go in peace, and take one line of the daf with you.', 'לכו לשלום, וקחו איתכם שורה אחת מהדף.']],
      rosh: [['Review it tonight. Tomorrow I will ask you.', 'חזרו על זה הלילה. מחר אשאל אתכם.']],
      chacham: [['The words keep opening when you return to them.', 'המילים ממשיכות להיפתח כשחוזרים אליהן.']],
      yoetz: [['Carry it gently through your day.', 'שאו את זה בעדינות לאורך היום.']]
    },
    noHebrewVoice: { all: [['This device has no Hebrew voice. The Hebrew is shown but not read aloud.', 'במכשיר זה אין קול עברי. העברית מוצגת אך אינה מוקראת.']] },
    learnerVoice: { all: [['Let us hear {name}.', 'נשמע את {name}.']] },
    learnerWord: { all: [['What about “{word}”?', 'ומה עם ״{word}״?']] },
    learnerJump: { all: [['Let us go to {ref}.', 'נעבור ל{ref}.']] },
    learnerKnew: { all: [['I knew it ✓', 'ידעתי ✓']] },
    learnerLook: { all: [['Show me where', 'הראו לי היכן']] }
  },
  // Optional close-reading tasks. A reference is the passage to open in the study session.
  methods: {
    shekalim: {
      title: ['Chavruta · trace the Yerushalmi', 'חברותא · לעקוב אחר הירושלמי'],
      start: ['One partner reads the line aloud. The other names the speaker, the rule or objection, and the practical result. Switch roles on the next line.',
        'אחד קורא את השורה בקול, והשני מציין מי הדובר, מה הדין או הקושיה, ומה יוצא למעשה. בשורה הבאה התחלפו.'],
      columns: [['Date or case', 'תאריך או מקרה'], ['Act or rule', 'מעשה או דין']],
      cases: {
        2: { ref: '1:1:1', question: ['What changes between 1 Adar and 15 Adar? Find one public action on each date.',
          'מה משתנה בין א׳ באדר לט״ו באדר? מצאו פעולה ציבורית אחת בכל תאריך.'],
          rows: [[['1 Adar', 'א׳ באדר'], ['Announce the shekalim and kilayim', 'מכריזים על השקלים ועל הכלאיים']],
            [['15 Adar', 'ט״ו באדר'], ['Repair roads, streets and mikvaot', 'מתקנים דרכים, רחובות ומקוואות']]] }
      },
      question: ['Pick one case on this amud. What happened, who acts, and what one detail would change the ruling? Compare Penei Moshe and Korban HaEdah on the same line.',
        'בחרו מקרה בעמוד. מה קרה, מי פועל, ואיזה פרט אחד ישנה את הדין? השוו את פני משה ואת קרבן העדה על אותה שורה.'],
      chapters: {
        1: ['Make a calendar with two columns: date and public action. Which line supplies each date?', 'הכינו לוח בשתי עמודות: תאריך ופעולה ציבורית. מהיכן לומדים כל תאריך?'],
        2: ['Trace who set aside the money and why. If the status of the money changes, mark the precise step in the text.', 'עקבו אחרי מי שהפריש את הכסף ולשם מה. אם מעמד הכסף משתנה, סמנו את השלב המדויק בטקסט.'],
        3: ['Track the treasury procedure in order. Separate the action, its timing, and any reason the text gives.', 'עקבו לפי הסדר אחרי פעולות הלשכה. הפרידו בין הפעולה, זמנה והטעם שניתן לה, אם נתפרש.'],
        4: ['Draw two columns for the fund and its use. For each expenditure, cite the phrase that assigns it to that fund.', 'ציירו שתי עמודות, מקור הכסף והשימוש בו. לכל הוצאה הביאו את הלשון המשייכת אותה לאותו מקור.'],
        5: ['List the person, the responsibility, and the next step. Where does one person’s role end and the next begin?', 'רשמו את בעל התפקיד, האחריות והשלב הבא. היכן מסתיים תפקידו של אחד ומתחיל תפקידו של השני?'],
        6: ['Sketch only what the passage locates or counts. Mark which details belong to the Mishnah and which come from the discussion.', 'ציירו רק את מה שהקטע ממקם או מונה. סמנו מה נאמר במשנה ומה נוסף בדיון.'],
        7: ['Make a two-column table of what is found and where it is found. Which circumstance changes its presumed status?', 'ערכו טבלה של מה שנמצא ושל מקום המציאה. איזו נסיבה משנה את חזקתו?'],
        8: ['Write down a case and the distinction that changes its ruling. Trace the wording back to the Mishnah or discussion.', 'רשמו מקרה ואת ההבחנה המשנה את דינו. חזרו ללשונה המדויקת של המשנה או של הסוגיה.']
      }
    },
    kinnim: {
      title: ['Chavruta · count the cases', 'חברותא · לספור את המקרים'],
      start: ['Read one case aloud. Your partner records the owner, the number of birds and their designation; then swap and check the count against the Mishnah.',
        'קראו מקרה אחד בקול. בן הזוג רושם את הבעלים, מספר הגוזלות וייעודם. התחלפו ובדקו את החשבון מול המשנה.'],
      columns: [['Item to track', 'מה רושמים'], ['Check against the Mishnah', 'בדיקה לפי המשנה']],
      cases: {
        23: { ref: '2:2', question: ['Two women start with two pairs each. One bird flies from the first group to the second. How many birds does the Mishnah disqualify in each group?',
          'לכל אחת משתי נשים שני קינים. גוזל אחד עף מהקבוצה הראשונה לשנייה. כמה נפסלים בכל קבוצה לפי המשנה?'],
          rows: [[['First group', 'קבוצה ראשונה'], ['One disqualified', 'אחד נפסל']],
            [['Second group', 'קבוצה שנייה'], ['One disqualified', 'אחד נפסל']]] },
        24: { ref: '3:2', question: ['Add the pairs before you count the birds. If all the birds in this example were offered above, how many in total belong to the valid half?',
          'חברו תחילה את הקינים, ואחר כך ספרו את הגוזלות. אם כולם נעשו למעלה במקרה הזה, כמה גוזלות יש במחצית הכשרה?'],
          rows: [[['Pairs', 'קינים'], ['1 + 2 + 3 + 10 + 100 = 116', '1 + 2 + 3 + 10 + 100 = 116']],
            [['Birds', 'גוזלות'], ['232 in all; 116 valid in the Mishnah’s case', '232 בסך הכול; 116 כשרים במקרה שבמשנה']]] },
        25: { ref: '3:6', question: ['Read the closing dissent. Which type of offering does Ben Azzai require twice? Then trace the vow and the obligation separately in the full Mishnah.',
          'קראו את הדעה החולקת שבסיום. איזה סוג קרבן בן עזאי מחייב פעמיים? לאחר מכן עקבו בנפרד אחרי הנדר והחובה במשנה השלמה.'],
          rows: [[['Ben Azzai', 'בן עזאי'], ['Two sin offerings (chattaot)', 'שתי חטאות']],
            [['Review the full case', 'חזרו למקרה השלם'], ['Vow, obligation, and what was already offered', 'נדר, חובה, ומה כבר הוקרב']]] }
      }
    },
    middot: {
      title: ['Chavruta · sketch the Temple measures', 'חברותא · לצייר את מידות המקדש'],
      start: ['One partner reads the directions and measures aloud. The other places them on a sketch and says which words justify each placement. Then swap.',
        'אחד קורא בקול את הכיוונים והמידות. השני מסמן אותם בתרשים ומצביע על מקורו של כל פרט בלשון המשנה. לאחר מכן התחלפו.'],
      columns: [['Feature', 'מרכיב'], ['Measure or location', 'מידה או מיקום']],
      cases: {
        34: { ref: '1:3', compass: true, question: ['Draw the enclosure and mark north. Place the five gates using the Mishnah’s directions, then check the sketch.',
          'ציירו את המתחם וסמנו את הצפון. מקמו את חמשת השערים לפי כיווני המשנה, ואז בדקו את התרשים.'],
          rows: [[['North', 'צפון'], ['Tadi Gate', 'שער טדי']], [['West', 'מערב'], ['Kiponus Gate', 'שער קיפונוס']],
            [['Temple Mount', 'הר הבית'], ['Schematic · not to scale', 'תרשים להמחשה']], [['East', 'מזרח'], ['Shushan Gate', 'שער שושן']],
            [['South', 'דרום'], ['Two Chuldah gates', 'שני שערי חולדה']]] },
        35: { ref: '2:5', question: ['Draw the Women’s Court and label its sides. On the sketch, put one chamber in each corner and compare their dimensions with the court itself.',
          'ציירו את עזרת הנשים וסמנו את מידותיה. הציבו לשכה אחת בכל פינה והשוו את מידות הלשכות למידות העזרה.'],
          rows: [[['Women’s Court', 'עזרת הנשים'], ['135 × 135 cubits', '135 × 135 אמה']],
            [['Four corner chambers', 'ארבע לשכות בפינות'], ['40 × 40 cubits each', '40 × 40 אמה כל אחת']]] },
        36: { ref: '3:7', question: ['Draw two openings and label height and width. Compare the Porch in 3:7 with the Sanctuary in 4:1.',
          'ציירו שני פתחים וסמנו גובה ורוחב. השוו את פתח האולם בג׳:ז׳ לפתח ההיכל בד׳:א׳.'],
          rows: [[['Porch opening (3:7)', 'פתח האולם (ג׳:ז׳)'], ['40 high × 20 wide, in cubits', 'גובה 40 ורוחב 20 אמה']],
            [['Sanctuary opening (4:1)', 'פתח ההיכל (ד׳:א׳)'], ['20 high × 10 wide, in cubits', 'גובה 20 ורוחב 10 אמה']]] },
        37: { ref: '5:1', question: ['Draw an east–west strip for the Court. Add the Mishnah’s six lengths, then compare the total with its north–south measure.',
          'ציירו רצועה ממזרח למערב לעזרה. חברו את ששת האורכים שבמשנה והשוו את הסכום למידה מצפון לדרום.'],
          rows: [[['East–west', 'ממזרח למערב'], ['11 + 11 + 32 + 22 + 100 + 11 = 187 cubits', '11 + 11 + 32 + 22 + 100 + 11 = 187 אמה']],
            [['North–south', 'מצפון לדרום'], ['135 cubits (Middot 5:2)', '135 אמה (מידות ה׳:ב׳)']]] }
      }
    }
  },
  prayers: {
    enter: {
      title: ['On entering the house of study', 'בכניסה לבית המדרש'],
      he: 'יְהִי רָצוֹן מִלְּפָנֶיךָ ה׳ אֱלֹהַי, שֶׁלֹּא יֶאֱרַע דְּבַר תַּקָּלָה עַל יָדִי, וְלֹא אֶכָּשֵׁל בִּדְבַר הֲלָכָה, וְיִשְׂמְחוּ בִּי חֲבֵרַי, וְלֹא אוֹמַר עַל טָמֵא טָהוֹר וְלֹא עַל טָהוֹר טָמֵא, וְלֹא יִכָּשְׁלוּ חֲבֵרַי בִּדְבַר הֲלָכָה, וְאֶשְׂמַח בָּהֶם.',
      en: 'May it be Thy will, O Lord my God, that no offence occur through me; that I stumble not in the matter of Halakah; that my colleagues have occasion to rejoice in me; that I pronounce not anything clean that is unclean, or unclean that is clean; that my colleagues stumble not through me in the matter of Halakah; and that I may have occasion to rejoice in them.'
    },
    leave: {
      title: ['Hodaah · on leaving the house of study', 'הוֹדָאָה · ביציאה מבית המדרש'],
      he: 'מוֹדֶה אֲנִי לְפָנֶיךָ ה׳ אֱלֹהַי, שֶׁשַּׂמְתָּ חֶלְקִי מִיּוֹשְׁבֵי בֵּית הַמִּדְרָשׁ, וְלֹא שַׂמְתָּ חֶלְקִי מִיּוֹשְׁבֵי קְרָנוֹת. שֶׁאֲנִי מַשְׁכִּים וְהֵם מַשְׁכִּימִים: אֲנִי מַשְׁכִּים לְדִבְרֵי תוֹרָה, וְהֵם מַשְׁכִּימִים לִדְבָרִים בְּטֵלִים. אֲנִי עָמֵל וְהֵם עֲמֵלִים: אֲנִי עָמֵל וּמְקַבֵּל שָׂכָר, וְהֵם עֲמֵלִים וְאֵינָם מְקַבְּלִים שָׂכָר. אֲנִי רָץ וְהֵם רָצִים: אֲנִי רָץ לְחַיֵּי הָעוֹלָם הַבָּא, וְהֵם רָצִים לִבְאֵר שַׁחַת.',
      en: 'I give thanks before Thee, O Lord my God, that Thou hast set my portion with those who sit in the House of Study and not with those who sit at street-corners; for I and they rise early: I to words of Torah, but they to vain matters; I and they labour, but I labour and receive a reward whereas they labour and receive no reward; I and they hasten: I to the life of the world to come, but they to the pit of destruction.'
    },
    hadran: {
      title: ['Hadran · on completing the Masechet', 'הַדְרָן · בסיום המסכת'],
      he: 'הַדְרָן עֲלָךְ מַסֶּכֶת {he} וְהַדְרָךְ עֲלָן, דַּעְתָּן עֲלָךְ מַסֶּכֶת {he} וְדַעְתָּךְ עֲלָן, לָא נִתְנְשֵׁי מִינָּךְ מַסֶּכֶת {he} וְלָא תִתְנְשֵׁי מִינָּן, לָא בְּעָלְמָא הָדֵין וְלָא בְּעָלְמָא דְאָתֵי.',
      en: 'We will return to you, Masechet {en}, and you will return to us. Our mind is on you, Masechet {en}, and your mind is on us. We will not forget you, Masechet {en}, and you will not forget us, not in this world and not in the world to come.'
    },
    source: ['Berakhot 28b (Mishnah Berakhot 4:2) · English: A. Cohen, Tractate Berakot, Cambridge 1921 (Public Domain)', 'ברכות כח ע״ב (משנה ברכות ד, ב)'],
    hadranSource: ['Traditional formula, said three times at a siyum · English translation for this reader', 'נוסח מסורתי, נאמר שלוש פעמים בסיום']
  }
};
