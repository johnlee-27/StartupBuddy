import { LegalPage, P, UL, SITE } from '@/components/Legal';

export const metadata = { title: 'Privacy Policy', description: 'How Venova collects, uses, shares and protects your personal data.' };

const mail = <a href={'mailto:' + SITE.email}>{SITE.email}</a>;

const sections = [
  {
    id: 'who', title: 'Who we are',
    body: <>
      <P>Venova is a platform that matches early-stage founders with investors, with E-Cells and incubators verifying the founders they know. It is run by the Venova team, based in {SITE.city}. In this policy, “Venova”, “we” and “us” mean that team.</P>
      <P>For the personal data described here, we decide why and how it is used. Under India’s Digital Personal Data Protection Act, 2023 (the “DPDP Act”), that makes us the data fiduciary, and you the data principal.</P>
    </>
  },
  {
    id: 'collect', title: 'What we collect',
    body: <>
      <P>We collect only what Venova needs to work:</P>
      <UL items={[
        <><strong>Account details:</strong> your name, email address, the type of account (founder, investor, or E-Cell or incubator) and your password. We store the password only as a one-way scrambled form (a bcrypt hash), never as you typed it.</>,
        <><strong>Founder profile:</strong> your startup’s name, one-line pitch, sector, stage, city, funding ask, team, traction, a link to your pitch deck, whether the company is registered, your role, LinkedIn link and short bio, and the E-Cell or incubator you ask to verify you.</>,
        <><strong>Investor profile:</strong> your headline, city, background, LinkedIn link, what you invest in (sectors, stages, cheque sizes, places), how many new conversations you take a month, your portfolio entries and whether your profile is visible.</>,
        <><strong>E-Cell or incubator profile:</strong> its name, type, institution, city, website, description and contact email, and the emails of investors and teammates you add.</>,
        <><strong>What you do on Venova:</strong> requests and the notes you send with them, accepts and passes with their reasons, messages, calls you book, pipeline stages, follows, demo days, line-ups and RSVPs, and verification decisions.</>,
        <><strong>Technical data:</strong> a login cookie that keeps you signed in, a record of failed log-ins for 24 hours to stop password guessing, and your light or dark theme choice, which stays in your own browser. Our hosting provider keeps standard server logs, such as IP address, browser type and the time of a request.</>
      ]} />
      <P>We do not use advertising or tracking cookies, we do not run third-party analytics, and we do not buy data about you from anyone.</P>
    </>
  },
  {
    id: 'use', title: 'How we use it',
    body: <>
      <UL items={[
        'To create and run your account and keep you signed in.',
        'To match founders and investors. The match score uses sector, stage, cheque size, geography and the startup’s readiness.',
        'To deliver requests, replies, messages, call bookings, verifications, demo-day line-ups and RSVPs to the people they are meant for, and to show you updates about them.',
        'To keep Venova safe: limit log-in attempts, enforce the weekly request limit, investigate misuse and respond to complaints.',
        'To meet legal duties, such as answering valid requests from authorities.'
      ]} />
      <P>We use your data on the basis of the consent you give when you sign up, and for the legitimate uses the DPDP Act allows, such as meeting a legal duty. We do not sell your personal data, and we do not use it to show you ads.</P>
    </>
  },
  {
    id: 'share', title: 'Who can see your information',
    body: <>
      <P>Venova exists to introduce people, so parts of your profile are shown to other users:</P>
      <UL items={[
        <><strong>Founder profiles</strong> are shown to investors on Venova, with the startup’s readiness and who verified it. Your pitch deck link is shown only to investors you have sent a request to, unless you turn that privacy setting off. Your email is shown to the E-Cell or incubator you ask to verify you.</>,
        <><strong>Investor profiles</strong> are shown to founders while your profile is visible. You can pause visibility at any time. E-Cells and incubators you follow see your name, headline and city.</>,
        <><strong>E-Cell and incubator profiles</strong> are shown to founders and investors while the public page is on.</>,
        <><strong>Requests and messages</strong> are seen only by the founder and investor involved. An E-Cell or incubator sees how many requests its startups have sent and how many were accepted, not the notes or messages.</>
      ]} />
      <P>We also use service providers who process data for us under contract and only on our instructions: Vercel Inc., which hosts the website, and Neon, which hosts our database. Their servers may be outside India. We will share data with authorities only when Indian law requires it, and never sell it.</P>
    </>
  },
  {
    id: 'keep', title: 'How long we keep it',
    body: <>
      <P>We keep your data while your account is open. When you delete your account from Settings, we delete your account and profile, and the requests, messages, pipeline entries and other records linked to it, straight away. Copies in our database provider’s backups are overwritten within its backup period, normally within a few days.</P>
      <P>Records of failed log-ins are kept for 24 hours. If the law requires us to keep something longer, for example to answer a legal claim or an order from an authority, we keep only that, and only as long as required.</P>
    </>
  },
  {
    id: 'rights', title: 'Your rights and choices',
    body: <>
      <P>Under the DPDP Act you can:</P>
      <UL items={[
        'Get a summary of your personal data we hold and how we use it.',
        'Correct, complete or update your data. You can edit most of it yourself on your Profile page.',
        'Erase your data. Delete your account from Settings, or ask us to.',
        'Withdraw consent. Deleting your account withdraws it. Withdrawal does not affect what was done before.',
        'Nominate another person to use these rights for you if you die or become unable to.',
        'Have your complaints heard by our grievance officer, and then by the Data Protection Board of India.'
      ]} />
      <P>To use any of these rights, write to {mail} from the email on your account. We may ask you to confirm it is you.</P>
    </>
  },
  {
    id: 'security', title: 'Security',
    body: <>
      <P>We protect your data with reasonable security safeguards: encrypted connections (HTTPS), passwords stored only as bcrypt hashes, signed login cookies that scripts on the page cannot read, checks that every change comes from someone allowed to make it, and limits on failed log-ins. No system is perfectly secure. If a breach affects your personal data, we will tell you and the Data Protection Board of India as the law requires.</P>
    </>
  },
  {
    id: 'children', title: 'Children',
    body: <P>Venova is for people aged 18 and over. We do not knowingly create accounts for anyone under 18. If you believe a child has made an account, write to {mail} and we will delete it.</P>
  },
  {
    id: 'demo', title: 'Demo accounts',
    body: <P>Demo accounts are shared by everyone who opens them and reset about every hour. Do not type real personal information into a demo account. Demo data is kept apart from real accounts: real users never see it.</P>
  },
  {
    id: 'grievance', title: 'Grievance officer',
    body: <>
      <P>If you have a question or complaint about your data or about content on Venova, contact our grievance officer:</P>
      <UL items={[<><strong>{SITE.grievanceOfficer}</strong>, Grievance Officer, Venova</>, <>Email: {mail}</>, <>{SITE.city}</>]} />
      <P>We will acknowledge your complaint within 24 hours and resolve it within 15 days of receiving it. If you are not satisfied with the outcome, you may appeal to the Grievance Appellate Committee under the Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Rules, 2021, or complain to the Data Protection Board of India.</P>
    </>
  },
  {
    id: 'changes', title: 'Changes to this policy',
    body: <P>If we change this policy, we will update the date at the top, and for important changes we will tell you on Venova or by email before they take effect.</P>
  }
];

export default function Page() {
  return (
    <LegalPage
      title="Privacy Policy"
      intro={<p style={{ margin: 0 }}>In short: we collect what Venova needs to match founders with investors, we show your profile only to the people it is meant for, we never sell your data or use it for ads, and you can see, fix or delete it at any time. Questions: {mail}.</p>}
      sections={sections}
      other={<a href="/terms">Terms of Use</a>}
    />
  );
}
