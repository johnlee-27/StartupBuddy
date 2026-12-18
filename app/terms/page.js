import { LegalPage, P, UL, SITE } from '@/components/Legal';

export const metadata = { title: 'Terms of Use', description: 'The rules for using Venova as a founder, investor, or E-Cell or incubator.' };

const mail = <a href={'mailto:' + SITE.email}>{SITE.email}</a>;

const sections = [
  {
    id: 'agree', title: 'Agreeing to these terms',
    body: <>
      <P>These terms are an agreement between you and the Venova team (“Venova”, “we”, “us”), based in {SITE.city}. By creating an account or using Venova, you agree to them and to our <a href="/privacy">Privacy Policy</a>. If you do not agree, please do not use Venova.</P>
      <P>If you use Venova for an organisation, such as a startup, a fund or an institution, you confirm you are allowed to accept these terms for it.</P>
    </>
  },
  {
    id: 'what', title: 'What Venova is, and is not',
    body: <>
      <P>Venova helps early-stage founders find investors whose sector, stage and cheque size fit them, and lets E-Cells and incubators verify the founders they know. Venova makes introductions. It is not a party to any deal between users.</P>
      <UL items={[
        'Venova is not a stock exchange, broker, investment adviser, fund or crowdfunding platform. Nothing on Venova is investment, legal, tax or financial advice, or an offer to buy or sell securities.',
        'Venova never holds, moves or handles money, and it takes no share of any amount raised.',
        'A match score shows how well a profile fits a stated thesis. It is not a judgement of a startup’s quality or a recommendation to invest.',
        'Verification by an E-Cell or incubator means that institution has told Venova the founders belong to it. It is not a guarantee of the startup, its claims or its future by Venova or the institution.'
      ]} />
      <P>You are responsible for your own decisions, your own checks (due diligence) and the terms of any deal you make. Founders and investors must follow the laws that apply to raising and investing money, including the Companies Act, 2013 and any rules on private placements and foreign investment.</P>
    </>
  },
  {
    id: 'accounts', title: 'Your account',
    body: <UL items={[
      'You must be at least 18 years old to create an account.',
      'Give accurate information and keep it up to date. Use your real name; do not pretend to be someone else or to represent an organisation you do not.',
      'Keep your password private. You are responsible for what happens under your account. Tell us at once at ' + SITE.email + ' if you think someone else has used it.',
      'One person, one account for each role. Accounts cannot be sold or transferred.'
    ]} />
  },
  {
    id: 'roles', title: 'Rules for each kind of account',
    body: <>
      <P><strong>Founders</strong> may send up to three requests to investors each week. Write honest notes, share only information you have the right to share, and do not exaggerate traction, team or funding.</P>
      <P><strong>Investors</strong> must describe their thesis, cheque size and background truthfully. Reply to requests with a decision; when you pass, choose the real reason. Do not use founders’ information for anything other than considering an investment in them.</P>
      <P><strong>E-Cells and incubators</strong> may verify only founders who really study or work at their institution, and only after a reasonable check. You may be asked to show how you checked. Add investors and teammates only with their agreement, and keep your institution’s details accurate.</P>
    </>
  },
  {
    id: 'content', title: 'Your content',
    body: <>
      <P>You keep ownership of what you put on Venova: profiles, notes, messages, deck links and the rest. You give Venova a non-exclusive, royalty-free licence to store, show and process it only so far as needed to run Venova, for example showing your profile to matched users and delivering your messages. This licence ends when you delete the content or your account, except for copies the law requires us to keep.</P>
      <P>You are responsible for your content. Do not post anything you do not have the right to share, including other people’s confidential information.</P>
    </>
  },
  {
    id: 'conduct', title: 'What you must not do',
    body: <UL items={[
      'Post anything false, misleading, defamatory, obscene, hateful, harassing or threatening, or anything that breaks Indian law, including the Information Technology Act, 2000 and its rules.',
      'Pretend to be another person or organisation, or claim a verification you do not have.',
      'Send spam or unsolicited promotions, or use Venova to raise money from the public.',
      'Copy, scrape or collect other users’ data, or use it outside Venova without their consent.',
      'Try to get around the request limit, the capacity limits or any security measure, or access accounts or data that are not yours.',
      'Upload or link to malware, or interfere with how Venova works.',
      'Put real personal information into shared demo accounts.'
    ]} />
  },
  {
    id: 'fees', title: 'Fees',
    body: <P>Venova is free to use today. If we introduce paid plans, for example for E-Cell and incubator dashboards, we will tell you the price and terms before you are charged anything, and paying will always be your choice.</P>
  },
  {
    id: 'ip', title: 'Venova’s rights',
    body: <P>The Venova name, logo, design and software belong to the Venova team. You may use Venova as these terms allow, but you may not copy, sell or build on the service itself without our written permission.</P>
  },
  {
    id: 'ending', title: 'Suspending or closing accounts',
    body: <P>You can delete your account at any time from Settings. We may warn, limit, suspend or close an account that breaks these terms or the law, or that puts other users at risk. Where it is fair and lawful, we will tell you why and give you a chance to respond.</P>
  },
  {
    id: 'liability', title: 'Disclaimers and liability',
    body: <>
      <P>Venova is a young service run by a small team and is provided “as is” and “as available”. We work to keep it accurate, secure and available, but we do not promise that it will always be error-free or uninterrupted, or that any user’s information is true.</P>
      <P>To the extent the law allows, Venova is not liable for any loss arising from dealings between users, including any investment made or not made, or for indirect or consequential losses. Nothing in these terms limits liability that cannot be limited under Indian law.</P>
      <P>You agree to cover Venova for claims and costs caused by your breach of these terms or your misuse of Venova.</P>
    </>
  },
  {
    id: 'complaints', title: 'Complaints and grievance officer',
    body: <>
      <P>To report content or a user, or to raise any complaint about Venova, contact our grievance officer, <strong>{SITE.grievanceOfficer}</strong>, at {mail}. We will acknowledge your complaint within 24 hours and resolve it within 15 days. You may appeal a decision to the Grievance Appellate Committee under the Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Rules, 2021.</P>
    </>
  },
  {
    id: 'law', title: 'Law and disputes',
    body: <P>These terms are governed by the laws of India. Courts in Mumbai, Maharashtra have exclusive jurisdiction over any dispute about them, subject to any right you have under consumer protection law to go to another forum.</P>
  },
  {
    id: 'changes', title: 'Changes to these terms',
    body: <P>We may update these terms as Venova grows. We will update the date at the top, and for important changes we will tell you on Venova or by email before they take effect. If you keep using Venova after that, the new terms apply.</P>
  }
];

export default function Page() {
  return (
    <LegalPage
      title="Terms of Use"
      intro={<p style={{ margin: 0 }}>In short: Venova introduces founders to investors and lets E-Cells and incubators vouch for founders. It is not investment advice and never handles money. Be honest, respect other people’s information, and make your own decisions. You must be 18 or older.</p>}
      sections={sections}
      other={<a href="/privacy">Privacy Policy</a>}
    />
  );
}
