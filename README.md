
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Работа на складе — набор персонала на крупные склады | Складская Логистика</title>
<meta name="description" content="Набор комплектовщиков, грузчиков, водителей погрузчика и кладовщиков на крупные склады по всей России. 60+ складов в 40 городах, 50 000+ сотрудников. Оформление за 1 день, выплаты каждую неделю, работа с ТСД, бесплатное жильё и питание. Без опыта.">
<meta name="theme-color" content="#0B0F16">
<meta property="og:title" content="Работа на складе — с первой сменой уже на этой неделе">
<meta property="og:description" content="Комплектовщики, грузчики, водители погрузчика, кладовщики. Оформление за день, выплаты каждую неделю, жильё и питание бесплатно.">
<meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%230B0F16'/%3E%3Cpath d='M16 7 6 12l10 5 10-5z' fill='%23FF8A1A'/%3E%3Cpath d='m6 17 10 5 10-5' stroke='%23FF8A1A' stroke-width='2' fill='none'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
/* ============ БАЗА ============ */
:root{
  --ink:#0B0F16;
  --ink-soft:#151B26;
  --ink-line:rgba(255,255,255,.10);
  --bg:#F5F6F8;
  --card:#FFFFFF;
  --text:#141922;
  --muted:#5D6675;
  --muted-2:#8A93A2;
  --line:rgba(17,24,39,.10);
  --accent:#FF8A1A;
  --accent-2:#FFC046;
  --accent-deep:#E97100;
  --ok:#16A34A;
  --radius:18px;
  --radius-sm:12px;
  --shadow:0 1px 2px rgba(16,24,40,.05), 0 12px 32px -12px rgba(16,24,40,.14);
  --shadow-lg:0 24px 70px -24px rgba(16,24,40,.30);
  --container:1180px;
}
*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{
  margin:0;background:var(--bg);color:var(--text);
  font-family:'Manrope',system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;
  font-size:16px;line-height:1.6;font-weight:500;
  -webkit-font-smoothing:antialiased;
}
img,svg{display:block;max-width:100%}
a{color:inherit;text-decoration:none}
button{font:inherit;color:inherit;cursor:pointer}
:focus-visible{outline:3px solid var(--accent-deep);outline-offset:2px;border-radius:6px}
.container{width:100%;max-width:var(--container);margin:0 auto;padding:0 24px}
section{scroll-margin-top:88px}
h1,h2,h3,h4{margin:0;line-height:1.12;letter-spacing:-.02em;font-weight:800}
p{margin:0}
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}

/* ============ КНОПКИ ============ */
.btn{
  --btn-bg:var(--accent);
  display:inline-flex;align-items:center;justify-content:center;gap:10px;
  height:52px;padding:0 26px;border:1px solid transparent;border-radius:14px;
  font-weight:800;font-size:15.5px;letter-spacing:-.01em;white-space:nowrap;
  background:var(--btn-bg);color:#241300;
  transition:transform .18s ease, box-shadow .25s ease, background .2s ease, color .2s ease, border-color .2s ease;
  box-shadow:0 10px 26px -12px rgba(255,138,26,.85);
}
.btn:hover{transform:translateY(-2px);box-shadow:0 18px 34px -14px rgba(255,138,26,.95)}
.btn:active{transform:translateY(0)}
.btn--sm{height:44px;padding:0 18px;font-size:14px;border-radius:11px}
.btn--primary{background:linear-gradient(135deg,var(--accent-2),var(--accent))}
.btn--ghost{background:transparent;color:var(--text);border-color:var(--line);box-shadow:none}
.btn--ghost:hover{border-color:rgba(17,24,39,.28);background:#fff}
.btn--dark{background:var(--ink);color:#fff;box-shadow:none}
.btn--dark:hover{background:var(--ink-soft)}
.btn--onDark{background:transparent;color:#fff;border-color:var(--ink-line);box-shadow:none}
.btn--onDark:hover{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.26)}
.btn--wide{width:100%}

/* ============ ШАПКА ============ */
.header{
  position:sticky;top:0;z-index:60;
  background:rgba(11,15,22,.86);
  backdrop-filter:blur(14px) saturate(140%);
  -webkit-backdrop-filter:blur(14px) saturate(140%);
  border-bottom:1px solid var(--ink-line);
  transition:box-shadow .3s ease, background .3s ease;
}
.header.is-scrolled{box-shadow:0 12px 30px -18px rgba(0,0,0,.8);background:rgba(11,15,22,.96)}
.header__actions .btn--primary.is-active{
  box-shadow:0 0 0 3px rgba(255,138,26,.34), 0 18px 34px -14px rgba(255,138,26,.95);
}
.header__inner{display:flex;align-items:center;gap:28px;height:72px}
.logo{display:flex;align-items:center;gap:11px;color:#fff;flex:0 0 auto}
.logo__mark{
  width:38px;height:38px;border-radius:11px;display:grid;place-items:center;flex:0 0 auto;
  background:linear-gradient(150deg,rgba(255,192,70,.20),rgba(255,138,26,.06));
  border:1px solid rgba(255,160,60,.30);
}
.logo__mark svg{width:22px;height:22px;stroke:var(--accent-2);fill:none;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.logo__text{font-size:17px;font-weight:800;letter-spacing:-.01em;line-height:1.1;white-space:nowrap}
.logo__text em{font-style:normal;color:var(--accent-2)}
.logo__sub{display:block;font-size:10.5px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.42);margin-top:5px}
.nav{display:flex;align-items:center;gap:22px;margin-left:auto}
.nav a{position:relative;font-size:14px;font-weight:600;color:rgba(255,255,255,.66);transition:color .18s ease;padding:6px 0}
.nav a:hover{color:#fff}
.nav a.is-active{color:#fff}
.nav a.is-active::after{
  content:"";position:absolute;left:0;right:0;bottom:-21px;height:2px;border-radius:2px;
  background:linear-gradient(90deg,var(--accent-2),var(--accent));
  box-shadow:0 0 14px rgba(255,138,26,.75);
}
.header__actions{display:flex;align-items:center;gap:16px;flex:0 0 auto}
.phone{display:flex;align-items:center;gap:8px;font-weight:800;font-size:15px;color:#fff;letter-spacing:-.01em}
.phone svg{width:17px;height:17px;fill:var(--accent-2);stroke:none;flex:0 0 auto}
.phone:hover{color:var(--accent-2)}
.burger{display:none;width:44px;height:44px;border:1px solid var(--ink-line);border-radius:11px;background:transparent;position:relative}
.burger span{position:absolute;left:12px;width:20px;height:2px;border-radius:2px;background:#fff;transition:transform .25s ease, opacity .2s ease}
.burger span:nth-child(1){top:16px}
.burger span:nth-child(2){top:21px}
.burger span:nth-child(3){top:26px}
.header.nav-open .burger span:nth-child(1){transform:translateY(5px) rotate(45deg)}
.header.nav-open .burger span:nth-child(2){opacity:0}
.header.nav-open .burger span:nth-child(3){transform:translateY(-5px) rotate(-45deg)}

/* ============ ГЕРОЙ ============ */
.hero{
  position:relative;overflow:hidden;isolation:isolate;
  background:radial-gradient(120% 90% at 82% 0%, #1B2230 0%, #0B0F16 58%);
  color:#fff;padding:72px 0 84px;
}
.hero::before{
  content:"";position:absolute;inset:0;z-index:-2;opacity:.5;
  background-image:linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px),
                   linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px);
  background-size:64px 64px;
  mask-image:radial-gradient(90% 70% at 50% 0%,#000 30%,transparent 85%);
  -webkit-mask-image:radial-gradient(90% 70% at 50% 0%,#000 30%,transparent 85%);
}
.hero::after{
  content:"";position:absolute;z-index:-1;width:760px;height:760px;right:-160px;top:-280px;
  background:radial-gradient(circle,rgba(255,138,26,.20),rgba(255,138,26,0) 62%);
  filter:blur(6px);pointer-events:none;
}
.hero__grid{display:grid;grid-template-columns:minmax(0,1.06fr) minmax(0,.94fr);gap:56px;align-items:center}
.hero__grid > *{min-width:0}
.eyebrow{
  display:inline-flex;align-items:center;gap:9px;height:34px;padding:0 14px;border-radius:100px;
  font-size:12.5px;font-weight:700;letter-spacing:.10em;text-transform:uppercase;
  color:var(--accent-2);background:rgba(255,138,26,.10);border:1px solid rgba(255,160,60,.28);
}
.eyebrow i{width:7px;height:7px;border-radius:50%;background:var(--ok);box-shadow:0 0 0 4px rgba(22,163,74,.18)}
.hero h1{font-size:clamp(34px,4.4vw,58px);margin:24px 0 0;letter-spacing:-.035em;line-height:1.04}
.hero h1 .hl{
  background:linear-gradient(100deg,var(--accent-2),var(--accent) 62%,#FF6A00);
  -webkit-background-clip:text;background-clip:text;color:transparent;
}
.hero__lead{margin:22px 0 0;max-width:560px;font-size:17.5px;line-height:1.62;color:rgba(255,255,255,.68);font-weight:500}
.hero__cta{display:flex;flex-wrap:wrap;gap:14px;margin-top:34px}
.hero__cta .btn--onDark{height:56px;padding:0 24px}
.hero__cta .btn--onDark span{display:flex;flex-direction:column;align-items:flex-start;line-height:1.15}
.hero__cta .btn--onDark small{font-size:11px;font-weight:600;color:rgba(255,255,255,.5);letter-spacing:.04em;text-transform:uppercase}
.hero__trust{display:flex;flex-wrap:wrap;gap:12px 26px;margin-top:34px;padding-top:26px;border-top:1px solid var(--ink-line)}
.hero__or{margin-top:18px;font-size:13.5px;font-weight:600;color:rgba(255,255,255,.5)}
.hero__badge{
  display:inline-flex;align-items:center;gap:10px;margin-top:20px;height:44px;padding:0 18px;border-radius:999px;
  background:linear-gradient(180deg,rgba(255,192,70,.18),rgba(255,138,26,.07));
  border:1px solid rgba(255,170,70,.36);font-size:14px;font-weight:700;color:rgba(255,255,255,.88);
  box-shadow:0 1px 0 rgba(255,255,255,.14) inset, 0 12px 26px -16px rgba(255,138,26,.95);
}
.hero__badge b{color:var(--accent-2);font-weight:800}
.hero__badge svg{width:16px;height:16px;stroke:var(--accent-2);fill:none;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;flex:0 0 auto}
.hero__or a{color:var(--accent-2);border-bottom:1px solid rgba(255,192,70,.4);transition:border-color .2s ease,color .2s ease}
.hero__or a:hover{color:#fff;border-color:#fff}
.trust{display:flex;align-items:center;gap:9px;font-size:13.5px;font-weight:600;color:rgba(255,255,255,.72)}
.trust svg{width:18px;height:18px;stroke:var(--ok);fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:0 0 auto}

/* герой-визуал */
.hero__visual{position:relative;display:flex;justify-content:center;align-items:center;padding:58px 0}
.tile{
  background:linear-gradient(170deg,#1C2431,#121821);border:1px solid rgba(255,255,255,.10);
  border-radius:22px;padding:24px;color:#fff;box-shadow:0 30px 70px -30px rgba(0,0,0,.9);
  backdrop-filter:blur(8px);
}
.tile--main{position:relative;z-index:2;width:100%;max-width:392px;animation:float 7s ease-in-out infinite}
.tile__top{display:flex;align-items:center;justify-content:space-between;gap:12px}
.pill{display:inline-flex;align-items:center;gap:7px;height:27px;padding:0 11px;border-radius:100px;font-size:11.5px;font-weight:800;letter-spacing:.04em;text-transform:uppercase}
.pill--live{color:#8DF0B4;background:rgba(22,163,74,.14);border:1px solid rgba(22,163,74,.32)}
.pill--live i{width:6px;height:6px;border-radius:50%;background:#39D97C;animation:pulse 1.9s ease-in-out infinite}
.tile__rate{font-size:19px;font-weight:800;letter-spacing:-.02em;color:var(--accent-2)}
.tile__rate small{display:block;font-size:10.5px;font-weight:600;color:rgba(255,255,255,.42);letter-spacing:.06em;text-transform:uppercase;text-align:right;margin-top:2px}
.tile__title{font-size:22px;font-weight:800;letter-spacing:-.02em;margin-top:16px}
.tile__list{list-style:none;margin:18px 0 0;padding:0;display:grid;gap:11px}
.tile__list li{display:flex;align-items:center;gap:10px;font-size:14.5px;font-weight:600;color:rgba(255,255,255,.78)}
.tile__list svg{width:16px;height:16px;stroke:var(--accent);fill:none;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;flex:0 0 auto}
.tile__foot{display:flex;align-items:center;gap:12px;margin-top:20px;padding-top:18px;border-top:1px solid rgba(255,255,255,.09);font-size:12.5px;font-weight:600;color:rgba(255,255,255,.52)}
.avatars{display:flex}
.avatars span{
  width:28px;height:28px;border-radius:50%;border:2px solid #121821;margin-left:-9px;
  display:grid;place-items:center;font-size:10.5px;font-weight:800;color:#241300;
  background:linear-gradient(140deg,#FFD58A,#FF9A2E);
}
.avatars span:first-child{margin-left:0}
.avatars span:nth-child(2){background:linear-gradient(140deg,#A8C7FF,#5E8BF0);color:#0A1526}
.avatars span:nth-child(3){background:linear-gradient(140deg,#B4F0CE,#4BD188);color:#08281A}
.tile--mini{
  position:absolute;z-index:3;padding:14px 18px;border-radius:16px;display:flex;align-items:center;gap:12px;
  font-size:13px;font-weight:700;box-shadow:0 22px 44px -22px rgba(0,0,0,.95);
}
.tile--a{left:-4px;top:0;animation:float 8.5s ease-in-out infinite .6s}
.tile--b{right:-4px;bottom:0;animation:float 7.6s ease-in-out infinite 1.4s}
.tile--mini .ico{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;flex:0 0 auto;background:rgba(255,138,26,.14);border:1px solid rgba(255,160,60,.26)}
.tile--mini .ico svg{width:17px;height:17px;stroke:var(--accent-2);fill:none;stroke-width:2}
.tile--mini small{display:block;font-size:10.5px;font-weight:600;color:rgba(255,255,255,.45);letter-spacing:.05em;text-transform:uppercase;margin-bottom:2px}

@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-11px)}}
@keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.35;transform:scale(.82)}}

/* ============ ПОЛОСА ЦИФР ============ */
.stats{background:var(--ink-soft);border-top:1px solid var(--ink-line);border-bottom:1px solid var(--ink-line);color:#fff;padding:38px 0}
.stats__grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.stat{position:relative;padding-left:20px}
.stat::before{content:"";position:absolute;left:0;top:6px;bottom:6px;width:2px;border-radius:2px;background:linear-gradient(var(--accent),rgba(255,138,26,0))}
.stat__num{font-size:clamp(26px,2.6vw,36px);font-weight:800;letter-spacing:-.03em;line-height:1;color:#fff}
.stat__num span{color:var(--accent-2)}
.stat__label{margin-top:9px;font-size:13px;font-weight:600;color:rgba(255,255,255,.54);line-height:1.35}

/* ============ СЕКЦИИ ============ */
.section{padding:88px 0}
.section--tight{padding:72px 0}
.section__head{max-width:720px;margin-bottom:44px}
.kicker{display:inline-flex;align-items:center;gap:8px;font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--accent-deep)}
.kicker i{width:22px;height:2px;background:currentColor;border-radius:2px}
.section h2{font-size:clamp(28px,3.4vw,42px);margin-top:14px;letter-spacing:-.03em}
.section__desc{margin-top:16px;font-size:16.5px;color:var(--muted);line-height:1.6}

/* ============ ВАКАНСИИ ============ */
.vacancies{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.vac{
  background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:26px 24px 22px;
  display:flex;flex-direction:column;box-shadow:var(--shadow);
  transition:transform .22s ease, box-shadow .28s ease, border-color .22s ease;
}
.vac:hover{transform:translateY(-4px);box-shadow:var(--shadow-lg);border-color:rgba(255,138,26,.42)}
.vac__head{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}
.vac__ico{width:42px;height:42px;border-radius:12px;display:grid;place-items:center;flex:0 0 auto;background:linear-gradient(150deg,rgba(255,192,70,.22),rgba(255,138,26,.08));border:1px solid rgba(255,138,26,.22)}
.vac__ico svg{width:20px;height:20px;stroke:var(--accent-deep);fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.vac__rate{text-align:right;font-size:17px;font-weight:800;letter-spacing:-.02em;white-space:nowrap}
.vac__rate small{display:block;font-size:11px;font-weight:600;color:var(--muted-2);letter-spacing:.04em;text-transform:uppercase;margin-top:3px}
.vac__title{font-size:19.5px;font-weight:800;letter-spacing:-.02em;margin-top:18px}
.vac__desc{margin-top:10px;font-size:14px;line-height:1.6;color:var(--muted);flex:1}
.vac__tags{display:flex;flex-wrap:wrap;gap:7px;margin-top:16px}
.tag{font-size:11.5px;font-weight:700;padding:5px 11px;border-radius:999px;background:#F1F3F6;color:#485060;letter-spacing:.01em}
.tag--accent{background:rgba(255,138,26,.12);color:#A95400}
.vac__link{
  display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:22px;
  width:100%;height:50px;padding:0 9px 0 22px;border-radius:999px;text-align:left;
  border:1px solid rgba(6,10,16,.85);color:#fff;
  background:linear-gradient(180deg,#28324A 0%,#161D29 52%,#0D121A 100%);
  font-size:14.5px;font-weight:800;letter-spacing:-.01em;
  box-shadow:
    0 1px 0 rgba(255,255,255,.18) inset,
    0 -1px 0 rgba(0,0,0,.55) inset,
    0 10px 22px -10px rgba(11,15,22,.70),
    0 2px 6px -2px rgba(11,15,22,.35);
  transition:transform .18s ease, box-shadow .25s ease;
}
.vac__link:hover{
  transform:translateY(-2px);
  box-shadow:
    0 1px 0 rgba(255,255,255,.24) inset,
    0 -1px 0 rgba(0,0,0,.55) inset,
    0 18px 30px -12px rgba(11,15,22,.75),
    0 4px 10px -4px rgba(11,15,22,.40);
}
.vac__link:active{
  transform:translateY(1px);
  box-shadow:
    0 1px 0 rgba(255,255,255,.08) inset,
    0 4px 10px -4px rgba(0,0,0,.55) inset,
    0 4px 10px -6px rgba(11,15,22,.5);
}
.vac__arrow{
  width:34px;height:34px;border-radius:50%;display:grid;place-items:center;flex:0 0 auto;color:#3A1D00;
  background:linear-gradient(160deg,#FFD27A,var(--accent) 62%,#F27300);
  box-shadow:0 1px 0 rgba(255,255,255,.55) inset, 0 -1px 0 rgba(180,80,0,.35) inset, 0 4px 10px -3px rgba(255,138,26,.75);
  transition:transform .22s ease;
}
.vac__link:hover .vac__arrow{transform:translateX(3px)}
.vac__arrow svg{width:16px;height:16px;stroke:currentColor;fill:none;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}

/* ============ УСЛОВИЯ ============ */
.benefits{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden}
.benefit{background:#fff;padding:30px 28px 32px;transition:background .2s ease}
.benefit:hover{background:#FCFCFD}
.benefit__ico{width:46px;height:46px;border-radius:13px;display:grid;place-items:center;background:var(--ink);}
.benefit__ico svg{width:21px;height:21px;stroke:var(--accent-2);fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.benefit h3{font-size:17.5px;margin-top:18px;letter-spacing:-.015em}
.benefit p{margin-top:9px;font-size:14px;line-height:1.6;color:var(--muted)}
.benefit--wide{display:flex;gap:22px;align-items:flex-start}
.benefit--wide .benefit__ico{flex:0 0 auto}
.benefit--wide h3{margin-top:2px}
.benefit--wide p{max-width:560px}
.benefits__banner{grid-column:1/-1;display:grid;grid-template-columns:1fr 1fr;gap:1px;background:var(--line)}

/* ============ ГЕОГРАФИЯ ============ */
.geo{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.geo__col{background:#fff;border:1px solid var(--line);border-radius:16px;padding:20px 20px 22px;box-shadow:var(--shadow);transition:box-shadow .25s ease,border-color .2s ease}
.geo__col:hover{box-shadow:var(--shadow-lg);border-color:rgba(255,138,26,.32)}
.geo__col h3{font-size:11.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--accent-deep)}
.geo__cities{display:flex;flex-wrap:wrap;gap:6px;margin-top:13px}
.geo__cities span{font-size:12.5px;font-weight:700;padding:5px 11px;border-radius:999px;background:#F1F3F6;color:#485060;transition:background .18s ease,color .18s ease}
.geo__col:hover .geo__cities span{background:#EDEFF3}
.geo__note{
  display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap;
  margin-top:20px;padding:22px 26px;border-radius:16px;background:#fff;border:1px dashed rgba(255,138,26,.45);
}
.geo__note p{font-size:14.5px;color:var(--muted);max-width:660px;line-height:1.55}
.geo__note b{color:var(--text)}

/* ============ ШАГИ ============ */
.steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;counter-reset:step}
.step{position:relative;padding-top:34px}
.step::before{
  content:"";position:absolute;left:0;right:0;top:11px;height:1px;background:repeating-linear-gradient(90deg,var(--line) 0 6px,transparent 6px 12px);
}
.step:last-child::before{right:calc(100% - 26px)}
.step__num{
  position:absolute;top:0;left:0;width:24px;height:24px;border-radius:8px;display:grid;place-items:center;
  font-size:12px;font-weight:800;background:var(--ink);color:var(--accent-2);
}
.step h3{font-size:17px;letter-spacing:-.015em;margin-top:14px}
.step p{margin-top:8px;font-size:14px;line-height:1.6;color:var(--muted)}

/* ============ ФОРМА ============ */
.apply{background:linear-gradient(180deg,#0B0F16,#121821 60%,#0B0F16);color:#fff;position:relative;overflow:hidden}
.apply::before{
  content:"";position:absolute;width:680px;height:680px;left:-220px;bottom:-380px;
  background:radial-gradient(circle,rgba(255,138,26,.16),transparent 62%);pointer-events:none;
}
.apply__grid{display:grid;grid-template-columns:minmax(0,1fr) 460px;gap:56px;align-items:start;position:relative}
.apply .section__desc{color:rgba(255,255,255,.6)}
.apply h2{color:#fff}
.apply__points{list-style:none;padding:0;margin:32px 0 0;display:grid;gap:18px;max-width:470px}
.apply__points li{display:flex;gap:13px;align-items:flex-start;font-size:14.5px;color:rgba(255,255,255,.72);line-height:1.55}
.apply__points .dot{width:24px;height:24px;border-radius:50%;flex:0 0 auto;display:grid;place-items:center;background:rgba(255,138,26,.14);border:1px solid rgba(255,160,60,.3)}
.apply__points .dot svg{width:13px;height:13px;stroke:var(--accent-2);fill:none;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.apply__points b{color:#fff;font-weight:800}
.contacts{margin-top:38px;padding-top:28px;border-top:1px solid var(--ink-line);display:grid;gap:14px;max-width:470px}
.contacts__row{display:flex;align-items:center;gap:12px;font-size:14px;color:rgba(255,255,255,.7);font-weight:600}
.contacts__row svg{width:17px;height:17px;stroke:var(--accent-2);fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;flex:0 0 auto}
.contacts__row svg.is-fill{fill:var(--accent-2);stroke:none;width:16px;height:16px}
.contacts__row a{color:#fff;font-weight:800}
.contacts__row a:hover{color:var(--accent-2)}
.messengers{display:flex;gap:10px;margin-top:6px}
.messengers a{
  display:inline-flex;align-items:center;gap:8px;height:42px;padding:0 16px;border-radius:11px;
  font-size:13.5px;font-weight:800;color:#fff;border:1px solid var(--ink-line);background:rgba(255,255,255,.04);
  transition:background .2s ease,border-color .2s ease,transform .18s ease;
}
.messengers a:hover{background:rgba(255,255,255,.09);border-color:rgba(255,255,255,.26);transform:translateY(-2px)}
.messengers svg{width:16px;height:16px;fill:currentColor}

.form-card{
  background:#fff;color:var(--text);border-radius:22px;padding:32px;box-shadow:0 40px 90px -40px rgba(0,0,0,.85);
  position:relative;
}
.form-card__title{font-size:21px;font-weight:800;letter-spacing:-.02em}
.form-card__sub{margin-top:8px;font-size:13.5px;color:var(--muted)}
.form{display:grid;gap:14px;margin-top:22px}
.field{display:grid;gap:7px}
.field label{font-size:12.5px;font-weight:800;letter-spacing:.02em;color:#3C4453}
.field input,.field select,.field textarea{
  width:100%;height:48px;padding:0 14px;border-radius:11px;border:1px solid #DDE1E8;background:#FAFBFC;
  font:inherit;font-size:15px;font-weight:600;color:var(--text);transition:border-color .18s ease,background .18s ease,box-shadow .18s ease;
}
.field textarea{height:82px;padding:12px 14px;resize:vertical;line-height:1.5}
.field select{
  appearance:none;-webkit-appearance:none;cursor:pointer;padding-right:38px;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%236B7484' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E");
  background-repeat:no-repeat;background-position:right 13px center;background-size:17px;
}
.field input::placeholder,.field textarea::placeholder{color:#A7AEBA;font-weight:500}
.field input:focus,.field select:focus,.field textarea:focus{
  outline:none;border-color:var(--accent);background:#fff;box-shadow:0 0 0 4px rgba(255,138,26,.14);
}
.field input[aria-invalid="true"],.field select[aria-invalid="true"]{border-color:#E5484D;background:#FFF7F7}
.field__error{display:none;font-size:12px;font-weight:700;color:#D93025}
.field.has-error .field__error{display:block}
.check{display:flex;gap:11px;align-items:flex-start;margin-top:4px}
.check input{
  width:19px;height:19px;flex:0 0 auto;margin:2px 0 0;accent-color:var(--accent-deep);border-radius:5px;cursor:pointer;
}
.check label{font-size:12px;font-weight:600;line-height:1.5;color:var(--muted);letter-spacing:0}
.check a{color:var(--accent-deep);font-weight:800;border-bottom:1px solid rgba(233,113,0,.35)}
.form__note{margin-top:4px;font-size:11.5px;font-weight:600;color:var(--muted-2);text-align:center}
.form.is-sending .btn{opacity:.7;pointer-events:none}
.form__success{display:none;text-align:center;padding:8px 4px 4px}
.form-card.is-done .form{display:none}
.form-card.is-done .form__success{display:block}
.form__success .ok-ico{
  width:62px;height:62px;border-radius:50%;margin:0 auto;display:grid;place-items:center;
  background:rgba(22,163,74,.10);border:1px solid rgba(22,163,74,.3);animation:pop .4s ease;
}
.form__success .ok-ico svg{width:28px;height:28px;stroke:var(--ok);fill:none;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.form__success h3{margin-top:18px;font-size:21px}
.form__success p{margin-top:10px;font-size:14px;color:var(--muted);line-height:1.6}
.form__success .messengers{margin-top:20px;justify-content:center;flex-wrap:wrap}
.form__success .messengers a{color:var(--text);border-color:var(--line);background:#F5F6F8}
.form__success .messengers a:hover{background:#EEF0F4}
.form__success .messengers svg{fill:currentColor;stroke:none}
@keyframes pop{0%{transform:scale(.6);opacity:0}100%{transform:scale(1);opacity:1}}

/* ============ FAQ ============ */
.faq{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:56px;align-items:start}
.faq__list{display:grid;gap:10px}
.acc{background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden;transition:box-shadow .25s ease,border-color .25s ease}
.acc[open]{box-shadow:var(--shadow);border-color:rgba(255,138,26,.34)}
.acc summary{
  list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:18px;
  padding:19px 22px;font-size:15px;font-weight:800;letter-spacing:-.01em;line-height:1.4;
}
.acc summary::-webkit-details-marker{display:none}
.acc summary .plus{position:relative;width:22px;height:22px;flex:0 0 auto;border-radius:50%;background:#F1F3F6;transition:background .2s ease,transform .25s ease}
.acc summary .plus::before,.acc summary .plus::after{
  content:"";position:absolute;left:50%;top:50%;background:#3C4453;border-radius:2px;transform:translate(-50%,-50%);
}
.acc summary .plus::before{width:10px;height:2px}
.acc summary .plus::after{width:2px;height:10px;transition:transform .25s ease,opacity .2s ease}
.acc[open] summary .plus{background:rgba(255,138,26,.16);transform:rotate(180deg)}
.acc[open] summary .plus::after{opacity:0}
.acc[open] summary .plus::before{background:var(--accent-deep)}
.acc__body{padding:0 22px 20px;font-size:14px;line-height:1.65;color:var(--muted)}

/* ============ ФУТЕР ============ */
.footer{background:var(--ink);color:rgba(255,255,255,.6);padding:56px 0 30px;border-top:1px solid var(--ink-line)}
.footer__grid{display:grid;grid-template-columns:1.3fr 1fr 1fr auto;gap:36px;align-items:start}
.footer .logo__text{color:#fff}
.footer__about{margin-top:18px;font-size:13.5px;line-height:1.6;max-width:290px;color:rgba(255,255,255,.5)}
.footer h4{font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:rgba(255,255,255,.4);margin-bottom:16px}
.footer__links{display:grid;gap:10px;font-size:14px;font-weight:600}
.footer__links a:hover{color:#fff}
.footer__contacts{display:grid;gap:12px;font-size:14px;font-weight:600}
.footer__contacts a{color:#fff;font-weight:800;font-size:16px}
.footer__contacts a:hover{color:var(--accent-2)}
.footer__bottom{
  margin-top:44px;padding-top:22px;border-top:1px solid var(--ink-line);
  display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;font-size:12px;color:rgba(255,255,255,.38);line-height:1.6;
}
.footer__bottom p{max-width:640px}

/* ============ МОБИЛЬНАЯ ПАНЕЛЬ ============ */
.mobile-bar{display:none;position:fixed;left:0;right:0;bottom:0;z-index:70;padding:10px 14px calc(10px + env(safe-area-inset-bottom));
  background:rgba(11,15,22,.95);backdrop-filter:blur(12px);border-top:1px solid var(--ink-line);gap:10px}
.mobile-bar .btn{flex:1;height:48px;font-size:14px}
.mobile-bar .btn--onDark{flex:0 0 48px;padding:0}

/* ============ АНИМАЦИЯ ПОЯВЛЕНИЯ ============ */
.reveal{opacity:0;transform:translateY(20px);transition:opacity .6s ease,transform .6s cubic-bezier(.22,.9,.28,1)}
.reveal.in{opacity:1;transform:none}
.reveal[data-delay="1"]{transition-delay:.07s}
.reveal[data-delay="2"]{transition-delay:.14s}
.reveal[data-delay="3"]{transition-delay:.21s}
.reveal[data-delay="4"]{transition-delay:.28s}
.reveal[data-delay="5"]{transition-delay:.35s}

/* ============ АДАПТИВ ============ */
@media (max-width:1080px){
  .hero__grid{grid-template-columns:minmax(0,1fr);gap:44px}
  .hero__visual{min-height:0;justify-content:flex-start}
  .tile--main{max-width:100%}
  .tile--a{left:auto;right:0;top:-14px}
  .tile--b{right:auto;left:0;bottom:-16px}
  .apply__grid{grid-template-columns:1fr;gap:40px}
  .form-card{max-width:560px}
  .faq{grid-template-columns:1fr;gap:32px}
  .footer__grid{grid-template-columns:1fr 1fr;gap:32px}
}
@media (max-width:920px){
  .nav{
    position:absolute;top:100%;left:0;right:0;flex-direction:column;align-items:stretch;gap:0;
    background:rgba(11,15,22,.98);border-bottom:1px solid var(--ink-line);
    padding:8px 24px 18px;display:none;
  }
  .header.nav-open .nav{display:flex}
  .nav a{padding:14px 0;border-bottom:1px solid rgba(255,255,255,.07);font-size:16px}
  .nav a:last-child{border-bottom:0}
  .nav a.is-active{color:var(--accent-2)}
  .nav a.is-active::after{display:none}
  .burger{display:block}
  .phone{display:none}
  .header__inner{height:64px;gap:14px}
  .header__actions .btn--sm{display:none}
  .vacancies,.benefits{grid-template-columns:repeat(2,1fr)}
  .geo{grid-template-columns:repeat(2,1fr)}
  .steps{grid-template-columns:repeat(2,1fr);row-gap:34px}
  .step:last-child::before{right:0}
  .stats__grid{grid-template-columns:repeat(2,1fr);row-gap:28px}
  .section{padding:68px 0}
}
@media (max-width:760px){
  .container{padding:0 18px}
  .hero{padding:44px 0 64px}
  .hero h1{margin-top:20px}
  .hero__lead{font-size:16px}
  .hero__cta{flex-direction:column;align-items:stretch}
  .hero__cta .btn{width:100%}
  .hero__visual{margin-top:8px;padding:22px 0 0}
  .hero__visual{flex-direction:column;align-items:stretch;gap:10px}
  .tile--main{max-width:100%}
  .tile--mini{position:static;margin-top:0;width:100%;justify-content:flex-start;animation:none}
  .tile--a,.tile--b{left:auto;right:auto;top:auto;bottom:auto}
  .vacancies,.benefits,.steps,.geo{grid-template-columns:1fr}
  .benefits{border-radius:16px}
  .form-card{padding:24px 20px;border-radius:18px}
  .footer__grid{grid-template-columns:1fr;gap:30px}
  .mobile-bar{display:flex}
  body{padding-bottom:70px}
  .acc summary{padding:16px 18px;font-size:14.5px}
  .acc__body{padding:0 18px 18px}
}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation-duration:.001ms !important;animation-iteration-count:1 !important;transition-duration:.001ms !important}
  html{scroll-behavior:auto}
  .reveal{opacity:1;transform:none}
}
@media print{
  .header,.mobile-bar,.apply,.hero__visual{display:none}
  body{background:#fff}
}
</style>
</head>
<body>

<!-- ===================== ШАПКА ===================== -->
<header class="header" id="top">
  <div class="container header__inner">
    <a class="logo" href="#top" aria-label="Складская Логистика — на главную">
      <span class="logo__mark" aria-hidden="true">
        <svg viewBox="0 0 24 24"><path d="M12 3 3 7.5 12 12l9-4.5z"/><path d="m3 12 9 4.5 9-4.5"/><path d="m3 16.5 9 4.5 9-4.5"/></svg>
      </span>
      <span>
        <span class="logo__text">Складская <em>Логистика</em></span>
        <span class="logo__sub">подбор персонала на склады</span>
      </span>
    </a>

    <nav class="nav" id="nav" aria-label="Основная навигация">
      <a href="#vacancies">Вакансии</a>
      <a href="#geo">География</a>
      <a href="#benefits">Условия</a>
      <a href="#process">Как устроиться</a>
      <a href="#faq">Вопросы</a>
    </nav>

    <div class="header__actions">
      <a class="phone" href="https://t.me/Ckladr" target="_blank" rel="noopener" data-tg>
        <svg viewBox="0 0 24 24"><path d="M21.7 4.3 2.9 11.6c-.9.35-.9.9-.1 1.13l4.5 1.4 1.7 5.2c.2.56.35.78.7.78.35 0 .5-.16.7-.35l2.6-2.5 4.4 3.25c.8.45 1.35.2 1.55-.75l2.8-13.1c.3-1.15-.4-1.66-1.05-1.36z"/></svg>
        <span data-tg-text>@Ckladr</span>
      </a>
      <a class="btn btn--primary btn--sm" href="#form">Оставить заявку</a>
      <button class="burger" type="button" aria-label="Меню" aria-expanded="false" aria-controls="nav">
        <span></span><span></span><span></span>
      </button>
    </div>
  </div>
</header>

<!-- ===================== ГЕРОЙ ===================== -->
<section class="hero">
  <div class="container hero__grid">
    <div>
      <span class="eyebrow"><i></i> Набор на крупные склады · по всей России</span>
      <h1>Работа на складе —<br><span class="hl">первая смена уже на этой неделе</span></h1>
      <p class="hero__lead">
        Комплектовщики, грузчики, водители погрузчика и кладовщики. Более 50 000 человек
        уже работают на наших складах по всей стране — 60+ комплексов в 40 городах.
        Оформление за день, выплаты каждую неделю, любой график. Работа с ТСД:
        терминал сам подсказывает ячейку.
      </p>

      <div class="hero__cta">
        <a class="btn btn--primary" href="#form">
          Заполнить заявку
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h13M12 5l7 7-7 7"/></svg>
        </a>
        <a class="btn btn--onDark" href="https://t.me/Ckladr" target="_blank" rel="noopener" data-tg>
          <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M21.7 4.3 2.9 11.6c-.9.35-.9.9-.1 1.13l4.5 1.4 1.7 5.2c.2.56.35.78.7.78.35 0 .5-.16.7-.35l2.6-2.5 4.4 3.25c.8.45 1.35.2 1.55-.75l2.8-13.1c.3-1.15-.4-1.66-1.05-1.36z"/></svg>
          <span>
            <small>Написать в Telegram</small>
            <span data-tg-text>@Ckladr</span>
          </span>
        </a>
      </div>

      <div class="hero__badge">
        <svg viewBox="0 0 24 24"><rect x="3" y="6" width="18" height="13" rx="2.5"/><path d="M3 11h18"/><circle cx="16.5" cy="14.6" r="1.2"/></svg>
        Первая смена — <b>от 4 500 ₽</b>
      </div>

      <p class="hero__or">Ответим в Telegram в течение 15 минут в рабочее время</p>

      <div class="hero__trust">
        <span class="trust"><svg viewBox="0 0 24 24"><path d="m4 12.5 5 5L20 6.5"/></svg> Без опыта — обучаем</span>
        <span class="trust"><svg viewBox="0 0 24 24"><path d="m4 12.5 5 5L20 6.5"/></svg> Выплаты каждую неделю</span>
        <span class="trust"><svg viewBox="0 0 24 24"><path d="m4 12.5 5 5L20 6.5"/></svg> Любой график, смены на выбор</span>
        <span class="trust"><svg viewBox="0 0 24 24"><path d="m4 12.5 5 5L20 6.5"/></svg> Оформление по ТК РФ</span>
      </div>
    </div>

    <div class="hero__visual" aria-hidden="true">
      <div class="tile tile--main">
        <div class="tile__top">
          <span class="pill pill--live"><i></i> Набор открыт</span>
          <span class="tile__rate">от 4 500 ₽<small>за смену</small></span>
        </div>
        <div class="tile__title">Комплектовщик заказов</div>
        <ul class="tile__list">
          <li><svg viewBox="0 0 24 24"><path d="m4 12.5 5 5L20 6.5"/></svg> Любой график: 2/2, 5/2, ночные</li>
          <li><svg viewBox="0 0 24 24"><path d="m4 12.5 5 5L20 6.5"/></svg> Общежитие в 10 минутах</li>
          <li><svg viewBox="0 0 24 24"><path d="m4 12.5 5 5L20 6.5"/></svg> Обучение с наставником в первый день</li>
          <li><svg viewBox="0 0 24 24"><path d="m4 12.5 5 5L20 6.5"/></svg> Работа с ТСД — сканер и маршрут</li>
        </ul>
        <div class="tile__foot">
          <div class="avatars"><span>ИК</span><span>АМ</span><span>ДС</span></div>
          <span>Места есть в 40 городах России</span>
        </div>
      </div>

      <div class="tile tile--mini tile--a">
        <span class="ico"><svg viewBox="0 0 24 24"><rect x="3" y="6" width="18" height="13" rx="2.5"/><path d="M3 11h18"/><circle cx="16.5" cy="14.6" r="1.2"/></svg></span>
        <span><small>Выплата</small>24 800 ₽ · вторник</span>
      </div>
      <div class="tile tile--mini tile--b">
        <span class="ico"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg></span>
        <span><small>Ответ на заявку</small>до 15 минут</span>
      </div>
    </div>
  </div>
</section>

<!-- ===================== ЦИФРЫ ===================== -->
<div class="stats">
  <div class="container stats__grid">
    <div class="stat reveal">
      <div class="stat__num"><span data-count="50000">0</span><span>+</span></div>
      <div class="stat__label">человек уже работают на наших складах по всей стране</div>
    </div>
    <div class="stat reveal" data-delay="1">
      <div class="stat__num"><span data-count="60">0</span><span>+</span></div>
      <div class="stat__label">складов-партнёров класса A и B</div>
    </div>
    <div class="stat reveal" data-delay="2">
      <div class="stat__num"><span data-count="40">0</span></div>
      <div class="stat__label">городов России — от Калининграда до Владивостока</div>
    </div>
    <div class="stat reveal" data-delay="3">
      <div class="stat__num"><span data-count="0">0</span></div>
      <div class="stat__label">задержек выплат за последний год</div>
    </div>
  </div>
</div>

<!-- ===================== ВАКАНСИИ ===================== -->
<section class="section" id="vacancies">
  <div class="container">
    <div class="section__head reveal">
      <span class="kicker"><i></i> Вакансии</span>
      <h2>Кого мы ищем прямо сейчас</h2>
      <p class="section__desc">Выберите направление — мы подберём склад ближе к дому и удобный график. На всех складах смены на выбор: 2/2, 5/2, ночные, выходные или подработка. Опыт нужен только для водителей техники, остальному научим.</p>
    </div>

    <div class="vacancies">
      <article class="vac reveal">
        <div class="vac__head">
          <span class="vac__ico"><svg viewBox="0 0 24 24"><path d="M12 3 3 7.5 12 12l9-4.5z"/><path d="m3 12 9 4.5 9-4.5"/><path d="m3 16.5 9 4.5 9-4.5"/></svg></span>
          <span class="vac__rate">от 4 500 ₽<small>за смену</small></span>
        </div>
        <h3 class="vac__title">Комплектовщик заказов</h3>
        <p class="vac__desc">Сборка заказов по ТСД: терминал подсказывает ячейку и маршрут, вы сканируете товар и упаковываете. Тёплый склад, обучение в первый день.</p>
        <div class="vac__tags"><span class="tag tag--accent">Без опыта</span><span class="tag tag--accent">Смены на выбор</span><span class="tag">2/2 · 5/2</span><span class="tag">ТСД</span></div>
        <button class="vac__link" type="button" data-vacancy="Комплектовщик заказов">
          <span>Записаться</span>
          <span class="vac__arrow"><svg viewBox="0 0 24 24"><path d="M5 12h13M12 5l7 7-7 7"/></svg></span>
        </button>
      </article>

      <article class="vac reveal" data-delay="1">
        <div class="vac__head">
          <span class="vac__ico"><svg viewBox="0 0 24 24"><rect x="3" y="8" width="18" height="12" rx="2"/><path d="M7 8V5h10v3"/><path d="M7 14h4"/></svg></span>
          <span class="vac__rate">от 3 000 ₽<small>за смену</small></span>
        </div>
        <h3 class="vac__title">Грузчик</h3>
        <p class="vac__desc">Погрузка и перемещение паллет по складу. Есть рохли и техника — тяжёлый труд сведён к минимуму.</p>
        <div class="vac__tags"><span class="tag tag--accent">Без опыта</span><span class="tag tag--accent">Смены на выбор</span><span class="tag">2/2</span><span class="tag">Подработка</span></div>
        <button class="vac__link" type="button" data-vacancy="Грузчик">
          <span>Записаться</span>
          <span class="vac__arrow"><svg viewBox="0 0 24 24"><path d="M5 12h13M12 5l7 7-7 7"/></svg></span>
        </button>
      </article>

      <article class="vac reveal" data-delay="2">
        <div class="vac__head">
          <span class="vac__ico"><svg viewBox="0 0 24 24"><path d="M3 17h13V9l-4-3H6a2 2 0 0 0-2 2z"/><circle cx="7" cy="18.5" r="1.6"/><circle cx="13" cy="18.5" r="1.6"/><path d="M16 11h2.6l2.4 3v3h-2.5"/></svg></span>
          <span class="vac__rate">от 4 200 ₽<small>за смену</small></span>
        </div>
        <h3 class="vac__title">Водитель погрузчика</h3>
        <p class="vac__desc">Штабелер, ричтрак или ВП. Современные склады класса A, техника не старше 2020 года.</p>
        <div class="vac__tags"><span class="tag">Опыт от 6 мес.</span><span class="tag tag--accent">Смены на выбор</span><span class="tag">Удостоверение</span></div>
        <button class="vac__link" type="button" data-vacancy="Водитель погрузчика">
          <span>Записаться</span>
          <span class="vac__arrow"><svg viewBox="0 0 24 24"><path d="M5 12h13M12 5l7 7-7 7"/></svg></span>
        </button>
      </article>

      <article class="vac reveal">
        <div class="vac__head">
          <span class="vac__ico"><svg viewBox="0 0 24 24"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/></svg></span>
          <span class="vac__rate">от 3 500 ₽<small>за смену</small></span>
        </div>
        <h3 class="vac__title">Кладовщик</h3>
        <p class="vac__desc">Приёмка, размещение, учёт в 1С/WMS. Отвечаете за порядок в зоне и корректность документов.</p>
        <div class="vac__tags"><span class="tag">Опыт желателен</span><span class="tag tag--accent">Смены на выбор</span><span class="tag">1С</span></div>
        <button class="vac__link" type="button" data-vacancy="Кладовщик">
          <span>Записаться</span>
          <span class="vac__arrow"><svg viewBox="0 0 24 24"><path d="M5 12h13M12 5l7 7-7 7"/></svg></span>
        </button>
      </article>

      <article class="vac reveal" data-delay="1">
        <div class="vac__head">
          <span class="vac__ico"><svg viewBox="0 0 24 24"><rect x="5" y="2.5" width="14" height="19" rx="2.5"/><path d="M9 7h6M9 11h6M9 15h3"/><path d="M17 19.5h-2"/></svg></span>
          <span class="vac__rate">от 3 300 ₽<small>за смену</small></span>
        </div>
        <h3 class="vac__title">Оператор склада · приёмка</h3>
        <p class="vac__desc">Работа с ТСД, проверка накладных, маркировка. Для тех, кто любит порядок и цифры.</p>
        <div class="vac__tags"><span class="tag tag--accent">Без опыта</span><span class="tag tag--accent">Смены на выбор</span><span class="tag">ТСД</span></div>
        <button class="vac__link" type="button" data-vacancy="Оператор склада / приёмка">
          <span>Записаться</span>
          <span class="vac__arrow"><svg viewBox="0 0 24 24"><path d="M5 12h13M12 5l7 7-7 7"/></svg></span>
        </button>
      </article>

      <article class="vac reveal" data-delay="2">
        <div class="vac__head">
          <span class="vac__ico"><svg viewBox="0 0 24 24"><path d="M3 7h13l5 5v5h-3"/><path d="M3 7v10h2"/><circle cx="7.5" cy="17.5" r="1.6"/><circle cx="15" cy="17.5" r="1.6"/><path d="m16 7 2 3h3"/></svg></span>
          <span class="vac__rate">от 2 900 ₽<small>за смену</small></span>
        </div>
        <h3 class="vac__title">Сортировщик посылок</h3>
        <p class="vac__desc">Сортировка на конвейере и сканирование ТСД. Можно брать 2–3 смены в неделю или работать полный день.</p>
        <div class="vac__tags"><span class="tag tag--accent">Без опыта</span><span class="tag tag--accent">Смены на выбор</span><span class="tag">Ночные</span></div>
        <button class="vac__link" type="button" data-vacancy="Сортировщик посылок">
          <span>Записаться</span>
          <span class="vac__arrow"><svg viewBox="0 0 24 24"><path d="M5 12h13M12 5l7 7-7 7"/></svg></span>
        </button>
      </article>
    </div>
  </div>
</section>

<!-- ===================== ГЕОГРАФИЯ ===================== -->
<section class="section section--tight" id="geo">
  <div class="container">
    <div class="section__head reveal">
      <span class="kicker"><i></i> География</span>
      <h2>Склады по всей России</h2>
      <p class="section__desc">Более 60 логистических комплексов в 40 городах — от Калининграда до Владивостока. Берём и местных, и вахту: жильё и дорогу организуем сами.</p>
    </div>

    <div class="geo">
      <div class="geo__col reveal">
        <h3>Москва и область</h3>
        <div class="geo__cities"><span>Москва</span><span>Химки</span><span>Домодедово</span><span>Подольск</span><span>Мытищи</span><span>Ногинск</span><span>Одинцово</span></div>
      </div>
      <div class="geo__col reveal" data-delay="1">
        <h3>Санкт-Петербург и СЗФО</h3>
        <div class="geo__cities"><span>Санкт-Петербург</span><span>Шушары</span><span>Всеволожск</span><span>Калининград</span><span>Мурманск</span><span>Великий Новгород</span></div>
      </div>
      <div class="geo__col reveal" data-delay="2">
        <h3>Центр</h3>
        <div class="geo__cities"><span>Тула</span><span>Ярославль</span><span>Воронеж</span><span>Рязань</span><span>Липецк</span><span>Тверь</span><span>Брянск</span></div>
      </div>
      <div class="geo__col reveal" data-delay="3">
        <h3>Приволжье</h3>
        <div class="geo__cities"><span>Нижний Новгород</span><span>Казань</span><span>Самара</span><span>Уфа</span><span>Пермь</span><span>Саратов</span><span>Пенза</span></div>
      </div>
      <div class="geo__col reveal">
        <h3>Юг</h3>
        <div class="geo__cities"><span>Ростов-на-Дону</span><span>Краснодар</span><span>Волгоград</span><span>Астрахань</span><span>Ставрополь</span><span>Сочи</span></div>
      </div>
      <div class="geo__col reveal" data-delay="1">
        <h3>Урал</h3>
        <div class="geo__cities"><span>Екатеринбург</span><span>Челябинск</span><span>Тюмень</span><span>Курган</span><span>Магнитогорск</span></div>
      </div>
      <div class="geo__col reveal" data-delay="2">
        <h3>Сибирь</h3>
        <div class="geo__cities"><span>Новосибирск</span><span>Красноярск</span><span>Омск</span><span>Иркутск</span><span>Барнаул</span><span>Кемерово</span></div>
      </div>
      <div class="geo__col reveal" data-delay="3">
        <h3>Дальний Восток</h3>
        <div class="geo__cities"><span>Владивосток</span><span>Хабаровск</span><span>Уссурийск</span><span>Якутск</span></div>
      </div>
    </div>

    <div class="geo__note reveal">
      <p><b>Нет вашего города в списке?</b> Оставьте заявку — подберём склад в соседнем регионе или оформим вахтой: проживание и дорога за наш счёт.</p>
      <a class="btn btn--dark btn--sm" href="#form">Подобрать склад</a>
    </div>
  </div>
</section>

<!-- ===================== УСЛОВИЯ ===================== -->
<section class="section section--tight" id="benefits">
  <div class="container">
    <div class="section__head reveal">
      <span class="kicker"><i></i> Условия</span>
      <h2>Что вы получаете, кроме зарплаты</h2>
      <p class="section__desc">Мы закрываем бытовые вопросы, чтобы вы просто выходили на смену и получали деньги вовремя.</p>
    </div>

    <div class="benefits reveal">
      <div class="benefit">
        <div class="benefit__ico"><svg viewBox="0 0 24 24"><rect x="3" y="6" width="18" height="13" rx="2.5"/><path d="M3 11h18"/><circle cx="16.5" cy="14.6" r="1.2"/></svg></div>
        <h3>Выплаты каждую неделю</h3>
        <p>Первая смена — от 4 500 ₽. Деньги на карту любого банка по вторникам, первую выплату получаете уже через неделю. Никаких вычетов за форму.</p>
      </div>
      <div class="benefit">
        <div class="benefit__ico"><svg viewBox="0 0 24 24"><path d="M4 11.5 12 4l8 7.5"/><path d="M6.5 10.5V20h11v-9.5"/><path d="M10 20v-5h4v5"/></svg></div>
        <h3>Жильё рядом со складом</h3>
        <p>Бесплатное общежитие для иногородних: койко-место, кухня, душ, 10–15 минут до склада. От общежития до склада возит корпоративный транспорт.</p>
      </div>
      <div class="benefit">
        <div class="benefit__ico"><svg viewBox="0 0 24 24"><path d="M6 4v7a2 2 0 0 0 4 0V4"/><path d="M8 11v9"/><path d="M16.5 4c2 1.6 2.5 4 2.5 6s-.8 3-2.5 3v7"/></svg></div>
        <h3>Бесплатное питание</h3>
        <p>Горячий обед в столовой склада за счёт компании на каждой смене. Есть зоны с кофе-поинтами.</p>
      </div>
      <div class="benefit">
        <div class="benefit__ico"><svg viewBox="0 0 24 24"><path d="M12 3.5 19 6v6c0 4-3 6.5-7 8.5-4-2-7-4.5-7-8.5V6z"/><path d="m9 12 2 2 4-4"/></svg></div>
        <h3>Оформление за 1 день</h3>
        <p>Трудовой договор по ТК РФ, официальный стаж, отпуск и больничный. Медкнижка — за наш счёт.</p>
      </div>
      <div class="benefit">
        <div class="benefit__ico"><svg viewBox="0 0 24 24"><path d="M3 8.5 12 4l9 4.5-9 4.5z"/><path d="M7 10.8V15c0 1.5 2.2 2.5 5 2.5s5-1 5-2.5v-4.2"/></svg></div>
        <h3>Обучение с нуля</h3>
        <p>Первый день работаете с наставником. Терминал, спецодежда и обувь — выдаём на месте.</p>
      </div>
      <div class="benefit">
        <div class="benefit__ico"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg></div>
        <h3>Любой график — на выбор</h3>
        <p>2/2, 5/2, дневные, ночные, выходные или подработка на 2–3 смены в неделю. График можно менять по ходу работы.</p>
      </div>
      <div class="benefits__banner">
        <div class="benefit benefit--wide">
          <div class="benefit__ico"><svg viewBox="0 0 24 24"><rect x="5" y="2.5" width="14" height="19" rx="2.5"/><path d="M9 7h6M9 11h6M9 15h3"/><path d="M12 18.5h.01"/></svg></div>
          <div>
            <h3>Работа с ТСД — терминалом сбора данных</h3>
            <p>Все склады оборудованы ТСД: сканер подсказывает ячейку, маршрут и остаток товара — ничего не нужно держать в голове. Терминал выдаём на смену, обучаем за 15 минут.</p>
          </div>
        </div>
        <div class="benefit benefit--wide">
          <div class="benefit__ico"><svg viewBox="0 0 24 24"><path d="M3 17h13V9l-4-3H6a2 2 0 0 0-2 2z"/><circle cx="7" cy="18.5" r="1.6"/><circle cx="13" cy="18.5" r="1.6"/><path d="M16 11h2.6l2.4 3v3h-2.5"/></svg></div>
          <div>
            <h3>Корпоративный транспорт до склада</h3>
            <p>Развозка от метро и от общежития до склада и обратно — за счёт компании. Дорога занимает 10–20 минут, расписание под смену. Для вахты организуем и междугороднюю дорогу.</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ===================== ШАГИ ===================== -->
<section class="section section--tight" id="process" style="padding-top:0">
  <div class="container">
    <div class="section__head reveal">
      <span class="kicker"><i></i> Как устроиться</span>
      <h2>Четыре шага — и вы на смене</h2>
      <p class="section__desc">От заявки до первой смены обычно 1–2 дня. Если деньги нужны срочно — есть склады с выходом в день обращения.</p>
    </div>

    <div class="steps">
      <div class="step reveal">
        <span class="step__num">1</span>
        <h3>Заявка</h3>
        <p>Заполните форму или напишите в Telegram. Хватит имени и телефона — остальное уточним в переписке.</p>
      </div>
      <div class="step reveal" data-delay="1">
        <span class="step__num">2</span>
        <h3>Ответ за 15 минут</h3>
        <p>Расскажем про склады рядом с вами, смены и оплату. Подберём вариант под ваш график.</p>
      </div>
      <div class="step reveal" data-delay="2">
        <span class="step__num">3</span>
        <h3>Экскурсия на склад</h3>
        <p>Покажем рабочую зону, столовую и жильё. Решение принимаете вы — без давления и «подпишите сейчас».</p>
      </div>
      <div class="step reveal" data-delay="3">
        <span class="step__num">4</span>
        <h3>Первая смена</h3>
        <p>Оформление, инструктаж и выход. Первую выплату получаете уже через неделю.</p>
      </div>
    </div>
  </div>
</section>

<!-- ===================== ФОРМА ===================== -->
<section class="section apply" id="form">
  <div class="container apply__grid">
    <div class="reveal">
      <span class="kicker" style="color:var(--accent-2)"><i></i> Заявка</span>
      <h2>Оставьте заявку — свяжемся в течение 15 минут</h2>
      <p class="section__desc">Ответим в рабочее время, расскажем про склады и условия и предложим 2–3 варианта рядом с домом — в любом регионе России. Без навязывания.</p>

      <ul class="apply__points">
        <li><span class="dot"><svg viewBox="0 0 24 24"><path d="m4 12.5 5 5L20 6.5"/></svg></span><span><b>Бесплатно для соискателя.</b> Мы не берём деньги за трудоустройство и оформление документов.</span></li>
        <li><span class="dot"><svg viewBox="0 0 24 24"><path d="m4 12.5 5 5L20 6.5"/></svg></span><span><b>Первая смена — от 4 500 ₽.</b> Выплата приходит уже на первой неделе работы.</span></li>
        <li><span class="dot"><svg viewBox="0 0 24 24"><path d="m4 12.5 5 5L20 6.5"/></svg></span><span><b>Смены на выбор</b> — 2/2, 5/2, ночные, выходные или подработка. График подстраиваем под вас, а не наоборот.</span></li>
        <li><span class="dot"><svg viewBox="0 0 24 24"><path d="m4 12.5 5 5L20 6.5"/></svg></span><span><b>Склады класса A и B</b> — тёплые помещения, современная техника, нормальные условия.</span></li>
        <li><span class="dot"><svg viewBox="0 0 24 24"><path d="m4 12.5 5 5L20 6.5"/></svg></span><span><b>Помогаем с документами:</b> медкнижка, патент, СНИЛС, регистрация — подскажем по шагам.</span></li>
      </ul>

      <div class="contacts">
        <div class="contacts__row">
          <svg class="is-fill" viewBox="0 0 24 24"><path d="M21.7 4.3 2.9 11.6c-.9.35-.9.9-.1 1.13l4.5 1.4 1.7 5.2c.2.56.35.78.7.78.35 0 .5-.16.7-.35l2.6-2.5 4.4 3.25c.8.45 1.35.2 1.55-.75l2.8-13.1c.3-1.15-.4-1.66-1.05-1.36z"/></svg>
          <a href="https://t.me/Ckladr" target="_blank" rel="noopener" data-tg><span data-tg-text>@Ckladr</span></a> — писать в Telegram, ответим быстрее
        </div>
        <div class="contacts__row">
          <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>
          Пн–Сб, 8:00–22:00 · заявки с сайта — без выходных
        </div>
        <div class="messengers">
          <a href="https://t.me/Ckladr" target="_blank" rel="noopener" data-tg>
            <svg viewBox="0 0 24 24"><path d="M21.7 4.3 2.9 11.6c-.9.35-.9.9-.1 1.13l4.5 1.4 1.7 5.2c.2.56.35.78.7.78.35 0 .5-.16.7-.35l2.6-2.5 4.4 3.25c.8.45 1.35.2 1.55-.75l2.8-13.1c.3-1.15-.4-1.66-1.05-1.36zm-3.2 3.1-6.9 6.2-.27 3.4-1.3-4 8-5.9c.35-.25.65-.1.47.3z"/></svg>
            Telegram
          </a>
        </div>
      </div>
    </div>

    <div class="form-card reveal" data-delay="1">
      <div class="form-card__title">Заявка на работу</div>
      <p class="form-card__sub">Заполните 3 поля — остальное уточним в переписке.</p>

      <form class="form" id="applyForm" action="https://formsubmit.co/ozonantone@gmail.com" method="POST" novalidate>
        <input type="hidden" name="_subject" value="Заявка с сайта — Складская Логистика">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_captcha" value="false">
        <div class="field">
          <label for="f-name">Как вас зовут</label>
          <input id="f-name" name="Имя" type="text" placeholder="Иван" autocomplete="given-name" required>
          <span class="field__error">Укажите имя — минимум 2 буквы</span>
        </div>

        <div class="field">
          <label for="f-phone">Телефон</label>
          <input id="f-phone" name="Телефон" type="tel" placeholder="+7 (999) 123-45-67" inputmode="tel" autocomplete="tel" required>
          <span class="field__error">Введите номер телефона полностью</span>
        </div>

        <div class="field">
          <label for="f-vacancy">Кого ищем для вас</label>
          <select id="f-vacancy" name="Вакансия" required>
            <option value="">Выберите вакансию</option>
            <option>Комплектовщик заказов</option>
            <option>Грузчик</option>
            <option>Водитель погрузчика</option>
            <option>Кладовщик</option>
            <option>Оператор склада / приёмка</option>
            <option>Сортировщик посылок</option>
            <option>Не определился — нужен совет</option>
          </select>
          <span class="field__error">Выберите вакансию</span>
        </div>

        <div class="field">
          <label for="f-city">Город или склад</label>
          <select id="f-city" name="Город">
            <option value="">Любой — подберите рядом с домом</option>
            <optgroup label="Москва и область">
              <option>Москва</option>
              <option>Химки</option>
              <option>Домодедово</option>
              <option>Подольск</option>
              <option>Мытищи</option>
              <option>Ногинск</option>
            </optgroup>
            <optgroup label="Санкт-Петербург и СЗФО">
              <option>Санкт-Петербург</option>
              <option>Всеволожск</option>
              <option>Калининград</option>
              <option>Мурманск</option>
              <option>Великий Новгород</option>
            </optgroup>
            <optgroup label="Центр">
              <option>Тула</option>
              <option>Ярославль</option>
              <option>Воронеж</option>
              <option>Рязань</option>
              <option>Липецк</option>
              <option>Тверь</option>
              <option>Брянск</option>
            </optgroup>
            <optgroup label="Приволжье">
              <option>Нижний Новгород</option>
              <option>Казань</option>
              <option>Самара</option>
              <option>Уфа</option>
              <option>Пермь</option>
              <option>Саратов</option>
              <option>Пенза</option>
            </optgroup>
            <optgroup label="Юг">
              <option>Ростов-на-Дону</option>
              <option>Краснодар</option>
              <option>Волгоград</option>
              <option>Астрахань</option>
              <option>Ставрополь</option>
              <option>Сочи</option>
            </optgroup>
            <optgroup label="Урал">
              <option>Екатеринбург</option>
              <option>Челябинск</option>
              <option>Тюмень</option>
              <option>Курган</option>
            </optgroup>
            <optgroup label="Сибирь">
              <option>Новосибирск</option>
              <option>Красноярск</option>
              <option>Омск</option>
              <option>Иркутск</option>
              <option>Барнаул</option>
              <option>Кемерово</option>
            </optgroup>
            <optgroup label="Дальний Восток">
              <option>Владивосток</option>
              <option>Хабаровск</option>
              <option>Уссурийск</option>
              <option>Якутск</option>
            </optgroup>
            <option>Другой город — подберите вариант</option>
            <option>Готов(а) к вахте в любом регионе</option>
          </select>
        </div>

        <div class="field">
          <label for="f-comment">Комментарий <span style="font-weight:600;color:#A7AEBA">— необязательно</span></label>
          <textarea id="f-comment" name="Комментарий" placeholder="Удобное время для связи, нужен ли график 2/2, нужно ли жильё"></textarea>
        </div>

        <div class="check field">
          <input id="f-consent" name="Согласие" type="checkbox" required>
          <label for="f-consent">Согласен с <a href="#privacy-note">обработкой персональных данных</a> и на связь по заявке</label>
          <span class="field__error">Нужно согласие на обработку данных</span>
        </div>

        <button class="btn btn--primary btn--wide" type="submit">
          Отправить заявку
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h13M12 5l7 7-7 7"/></svg>
        </button>
        <p class="form__note">Заявка сразу уходит на почту. Мы не передаём номер третьим лицам и не рассылаем спам</p>
        <p class="form__fallback" id="formFallback" hidden style="font-size:12.5px;font-weight:700;color:#B4451C;text-align:center;line-height:1.6">
          Не удалось отправить автоматически.
          <button type="button" id="nativeSubmit" style="font:inherit;font-weight:800;color:var(--accent-deep);background:none;border:0;border-bottom:1px solid currentColor;padding:0;cursor:pointer">Отправьте ещё раз</button>
          — или напишите в <a href="https://t.me/Ckladr" target="_blank" rel="noopener" data-tg style="color:var(--accent-deep);border-bottom:1px solid currentColor">Telegram</a>.
        </p>
      </form>

      <div class="form__success" id="formSuccess" role="status" aria-live="polite">
        <div class="ok-ico"><svg viewBox="0 0 24 24"><path d="m4 12.5 5 5L20 6.5"/></svg></div>
        <h3>Заявка принята</h3>
        <p>Спасибо! Мы свяжемся с вами в течение 15 минут в рабочее время.<br>Хотите быстрее — напишите сразу в Telegram:</p>
        <div class="messengers">
          <a href="https://t.me/Ckladr" target="_blank" rel="noopener" data-tg>
            <svg viewBox="0 0 24 24"><path d="M21.7 4.3 2.9 11.6c-.9.35-.9.9-.1 1.13l4.5 1.4 1.7 5.2c.2.56.35.78.7.78.35 0 .5-.16.7-.35l2.6-2.5 4.4 3.25c.8.45 1.35.2 1.55-.75l2.8-13.1c.3-1.15-.4-1.66-1.05-1.36z"/></svg>
            <span data-tg-text>@Ckladr</span>
          </a>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ===================== FAQ ===================== -->
<section class="section" id="faq">
  <div class="container faq">
    <div class="reveal">
      <span class="kicker"><i></i> Вопросы</span>
      <h2>Частое, что спрашивают до первой смены</h2>
      <p class="section__desc">Если не нашли ответ — напишите в Telegram, ответим честно, даже если не подходим.</p>
      <a class="btn btn--ghost" href="https://t.me/Ckladr" target="_blank" rel="noopener" data-tg style="margin-top:26px">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M21.7 4.3 2.9 11.6c-.9.35-.9.9-.1 1.13l4.5 1.4 1.7 5.2c.2.56.35.78.7.78.35 0 .5-.16.7-.35l2.6-2.5 4.4 3.25c.8.45 1.35.2 1.55-.75l2.8-13.1c.3-1.15-.4-1.66-1.05-1.36z"/></svg>
        <span data-tg-text>@Ckladr</span>
      </a>
    </div>

    <div class="faq__list reveal" data-delay="1">
      <details class="acc" open>
        <summary>Нужен ли опыт работы на складе? <span class="plus" aria-hidden="true"></span></summary>
        <div class="acc__body">Нет. Большинство наших сотрудников пришли без опыта. В первый день работаете с наставником, ТСД (терминал сбора данных) и остальные инструменты выдаём на складе — научим обращаться с терминалом за 15–20 минут. Для водителей погрузчика нужны удостоверение и практика от полугода.</div>
      </details>
      <details class="acc">
        <summary>Как быстро можно выйти на смену? <span class="plus" aria-hidden="true"></span></summary>
        <div class="acc__body">Обычно 1–2 дня с момента заявки: переписка, экскурсия, оформление. На некоторых складах есть выход в день обращения — уточните это в Telegram, если деньги нужны срочно.</div>
      </details>
      <details class="acc">
        <summary>Как проходят выплаты? <span class="plus" aria-hidden="true"></span></summary>
        <div class="acc__body">Раз в неделю, по вторникам, на карту любого банка. Сумма за смену и порядок выплат фиксируются в договоре до выхода на работу — без «серых» схем и вычетов за спецодежду.</div>
      </details>
      <details class="acc">
        <summary>Можно ли выбрать график и смены? <span class="plus" aria-hidden="true"></span></summary>
        <div class="acc__body">Да, график — полностью на ваш выбор. На всех складах есть смены 2/2, 5/2, дневные и ночные, смены выходного дня и подработка на 2–3 дня в неделю. Расписание согласуете при общении, а поменять его можно и по ходу работы — достаточно предупредить бригадира заранее.</div>
      </details>
      <details class="acc">
        <summary>Есть ли работа вахтой в другом регионе? <span class="plus" aria-hidden="true"></span></summary>
        <div class="acc__body">Да. Есть вахта 15, 30 и 60 дней в других регионах — от Калининграда до Владивостока. Проживание бесплатное, дорогу до склада организуем и компенсируем. Для вахты достаточно паспорта и документов на работу.</div>
      </details>
      <details class="acc">
        <summary>Есть ли жильё для иногородних? <span class="plus" aria-hidden="true"></span></summary>
        <div class="acc__body">Да, бесплатное общежитие рядом со складом: койко-место, кухня, душ, стиральная машина. Место предоставляем после первой смены. Приезжим помогаем с регистрацией.</div>
      </details>
      <details class="acc">
        <summary>Можно ли устроиться с патентом или без гражданства РФ? <span class="plus" aria-hidden="true"></span></summary>
        <div class="acc__body">Да, если есть документы на работу: патент, РВП или ВНЖ. Оформляем по ТК РФ, помогаем с медкнижкой и СНИЛС. Гражданство РФ не обязательно — важно легальное право на работу.</div>
      </details>
      <details class="acc">
        <summary>Можно ли работать на подработке? <span class="plus" aria-hidden="true"></span></summary>
        <div class="acc__body">Да. Есть смены на 2–3 дня в неделю, ночные смены, выходные и короткие смены по 6–8 часов. Можно совмещать с учёбой или основной работой — график собирается под вас.</div>
      </details>
      <details class="acc">
        <summary>Что взять с собой на первую смену? <span class="plus" aria-hidden="true"></span></summary>
        <div class="acc__body">Паспорт (и документы на работу, если вы не гражданин РФ). Спецодежду, обувь, терминал и перчатки выдаём на складе. Смену лучше начать с сытного завтрака — обед у нас бесплатный.</div>
      </details>
    </div>
  </div>
</section>

<!-- ===================== ФУТЕР ===================== -->
<footer class="footer">
  <div class="container">
    <div class="footer__grid">
      <div>
        <a class="logo" href="#top">
          <span class="logo__mark" aria-hidden="true">
            <svg viewBox="0 0 24 24"><path d="M12 3 3 7.5 12 12l9-4.5z"/><path d="m3 12 9 4.5 9-4.5"/><path d="m3 16.5 9 4.5 9-4.5"/></svg>
          </span>
          <span><span class="logo__text">Складская <em>Логистика</em></span></span>
        </a>
        <p class="footer__about">Подбор линейного персонала на крупные логистические комплексы по всей России: 40 городов, более 60 складов, 50 000+ сотрудников уже работают с нами. С 2016 года.</p>
      </div>

      <div>
        <h4>Вакансии</h4>
        <div class="footer__links">
          <a href="#vacancies">Комплектовщик</a>
          <a href="#vacancies">Грузчик</a>
          <a href="#vacancies">Водитель погрузчика</a>
          <a href="#vacancies">Кладовщик</a>
        </div>
      </div>

      <div>
        <h4>Соискателям</h4>
        <div class="footer__links">
          <a href="#benefits">Условия работы</a>
          <a href="#geo">География складов</a>
          <a href="#process">Как устроиться</a>
          <a href="#faq">Частые вопросы</a>
          <a href="#form">Оставить заявку</a>
        </div>
      </div>

      <div>
        <h4>Контакты</h4>
        <div class="footer__contacts">
          <a href="https://t.me/Ckladr" target="_blank" rel="noopener" data-tg><span data-tg-text>@Ckladr</span></a>
          <span>Пн–Сб, 8:00–22:00</span>
          <div class="messengers">
            <a href="https://t.me/Ckladr" target="_blank" rel="noopener" data-tg>
              <svg viewBox="0 0 24 24"><path d="M21.7 4.3 2.9 11.6c-.9.35-.9.9-.1 1.13l4.5 1.4 1.7 5.2c.2.56.35.78.7.78.35 0 .5-.16.7-.35l2.6-2.5 4.4 3.25c.8.45 1.35.2 1.55-.75l2.8-13.1c.3-1.15-.4-1.66-1.05-1.36z"/></svg>
              <span data-tg-text>@Ckladr</span>
            </a>
          </div>
        </div>
      </div>
    </div>

    <div class="footer__bottom">
      <p id="privacy-note">Отправляя заявку, вы даёте согласие на обработку персональных данных (имя, телефон, город) исключительно для связи по вопросу трудоустройства. Данные не передаются третьим лицам и удаляются по запросу.</p>
      <p>© <span id="year">2026</span> Складская Логистика · Информация на сайте не является публичной офертой</p>
    </div>
  </div>
</footer>

<div class="mobile-bar">
  <a class="btn btn--primary" href="#form">Оставить заявку</a>
  <a class="btn btn--onDark" href="https://t.me/Ckladr" target="_blank" rel="noopener" data-tg aria-label="Написать в Telegram">
    <svg width="19" height="19" viewBox="0 0 24 24" fill="currentColor"><path d="M21.7 4.3 2.9 11.6c-.9.35-.9.9-.1 1.13l4.5 1.4 1.7 5.2c.2.56.35.78.7.78.35 0 .5-.16.7-.35l2.6-2.5 4.4 3.25c.8.45 1.35.2 1.55-.75l2.8-13.1c.3-1.15-.4-1.66-1.05-1.36z"/></svg>
  </a>
  <a class="btn btn--onDark" href="#form" aria-label="Оставить заявку">
    <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h13M12 5l7 7-7 7"/></svg>
  </a>
</div>

<script>
/* =========================================================
   НАСТРОЙКИ — меняйте только этот блок
   ========================================================= */
const CONFIG = {
  telegram: 'Ckladr',                   // логин Telegram без @ — основной канал связи
  email: 'ozonantone@gmail.com',        // куда приходят заявки
  // Отправка заявок на почту через FormSubmit (бесплатно, без регистрации и сервера).
  // ВАЖНО: сайт должен быть открыт по адресу http(s)://, а не двойным щелчком по файлу.
  // После первой заявки FormSubmit пришлёт на этот адрес письмо со ссылкой активации —
  // её нужно открыть один раз, иначе заявки не будут доходить.
  // Альтернативы: 'https://formspree.io/f/ВАШ_ID' или свой endpoint (POST, JSON).
  endpoint: 'https://formsubmit.co/ajax/ozonantone@gmail.com'
};

/* ---------- подстановка контактов ---------- */
(function applyConfig(){
  document.querySelectorAll('[data-tg]').forEach(el => el.href = 'https://t.me/' + CONFIG.telegram.replace(/^@/,''));
  document.querySelectorAll('[data-tg-text]').forEach(el => el.textContent = '@' + CONFIG.telegram.replace(/^@/,''));
  const y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();

/* ---------- шапка ---------- */
const header = document.querySelector('.header');
const onScroll = () => header.classList.toggle('is-scrolled', window.scrollY > 12);
onScroll();
window.addEventListener('scroll', onScroll, {passive:true});

/* ---------- мобильное меню ---------- */
const burger = document.querySelector('.burger');
const nav = document.getElementById('nav');
const closeNav = () => { header.classList.remove('nav-open'); burger.setAttribute('aria-expanded','false'); };
burger.addEventListener('click', () => {
  const open = header.classList.toggle('nav-open');
  burger.setAttribute('aria-expanded', String(open));
});
nav.querySelectorAll('a').forEach(a => a.addEventListener('click', closeNav));
document.addEventListener('keydown', e => { if (e.key === 'Escape') closeNav(); });

/* ---------- подсветка активного пункта меню ---------- */
const navLinks = Array.from(nav.querySelectorAll('a[href^="#"]'));
const navSections = navLinks
  .map(a => document.querySelector(a.getAttribute('href')))
  .filter(Boolean)
  .sort((a, b) => a.offsetTop - b.offsetTop);

function setActiveNav(){
  if (!navSections.length) return;
  const probe = window.scrollY + 160;
  let currentId = '';
  navSections.forEach(sec => { if (sec.offsetTop <= probe) currentId = sec.id; });
  const atBottom = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 8;
  if (atBottom) currentId = navSections[navSections.length - 1].id;
  if (!currentId) currentId = navSections[0].id;
  navLinks.forEach(a => a.classList.toggle('is-active', a.getAttribute('href') === '#' + currentId));

  // кнопка «Оставить заявку» в шапке подсвечивается на разделе с формой
  const cta = document.querySelector('.header__actions .btn--primary');
  const formSec = document.getElementById('form');
  if (cta && formSec) {
    const top = formSec.offsetTop;
    const active = probe >= top && probe < top + formSec.offsetHeight;
    cta.classList.toggle('is-active', active);
  }
}
setActiveNav();
window.addEventListener('scroll', setActiveNav, {passive:true});
window.addEventListener('resize', setActiveNav);
window.addEventListener('load', setActiveNav);

/* ---------- появление блоков + счётчики ---------- */
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

function animateCount(el){
  const target = Number(el.dataset.count || 0);
  if (!target) { el.textContent = '0'; return; }
  if (reduceMotion) { el.textContent = target.toLocaleString('ru-RU'); return; }
  const dur = 1200, start = performance.now();
  const tick = now => {
    const p = Math.min((now - start) / dur, 1);
    const eased = 1 - Math.pow(1 - p, 3);
    el.textContent = Math.round(target * eased).toLocaleString('ru-RU').replace(/\u00A0/g, '\u2009');
    if (p < 1) requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
}

const io = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (!entry.isIntersecting) return;
    entry.target.classList.add('in');
    entry.target.querySelectorAll('[data-count]').forEach(animateCount);
    if (entry.target.hasAttribute('data-count')) animateCount(entry.target);
    io.unobserve(entry.target);
  });
}, {threshold:.18, rootMargin:'0px 0px -40px 0px'});

document.querySelectorAll('.reveal').forEach(el => io.observe(el));

/* ---------- клик по вакансии → в форму ---------- */
const vacancySelect = document.getElementById('f-vacancy');
const nameInput = document.getElementById('f-name');
document.querySelectorAll('[data-vacancy]').forEach(btn => {
  btn.addEventListener('click', () => {
    const value = btn.dataset.vacancy;
    const hasOption = [...vacancySelect.options].some(o => o.value === value);
    vacancySelect.value = hasOption ? value : '';
    vacancySelect.closest('.field').classList.remove('has-error');
    vacancySelect.removeAttribute('aria-invalid');
    document.getElementById('form').scrollIntoView({behavior: reduceMotion ? 'auto' : 'smooth', block:'start'});
    setTimeout(() => nameInput.focus({preventScroll:true}), reduceMotion ? 0 : 520);
  });
});

/* ---------- маска телефона ---------- */
const phoneInput = document.getElementById('f-phone');
function formatPhone(raw){
  let d = raw.replace(/\D/g,'');
  if (d.startsWith('8')) d = '7' + d.slice(1);
  if (!d.startsWith('7')) d = '7' + d;
  d = d.slice(0, 11);
  let out = '+7';
  if (d.length > 1) out += ' (' + d.slice(1,4);
  if (d.length >= 5) out += ') ' + d.slice(4,7);
  if (d.length >= 8) out += '-' + d.slice(7,9);
  if (d.length >= 10) out += '-' + d.slice(9,11);
  return out;
}
phoneInput.addEventListener('focus', () => { if (!phoneInput.value) phoneInput.value = '+7 ('; });
phoneInput.addEventListener('input', () => { phoneInput.value = formatPhone(phoneInput.value); });
phoneInput.addEventListener('blur', () => { if (phoneInput.value.replace(/\D/g,'').length <= 1) phoneInput.value = ''; });

/* ---------- валидация и отправка ---------- */
const form = document.getElementById('applyForm');
const formCard = document.querySelector('.form-card');
const submitBtn = form.querySelector('button[type="submit"]');
const consent = document.getElementById('f-consent');
const comment = document.getElementById('f-comment');
const city = document.getElementById('f-city');

const setError = (el, on) => {
  const field = el.closest('.field');
  field.classList.toggle('has-error', on);
  el.setAttribute('aria-invalid', String(on));
};
const clearErrorOnInput = el => {
  el.addEventListener('input', () => setError(el, false));
  el.addEventListener('change', () => setError(el, false));
};
[nameInput, phoneInput, vacancySelect, consent].forEach(clearErrorOnInput);

function validate(){
  const problems = [];
  if (nameInput.value.trim().length < 2) { setError(nameInput, true); problems.push(nameInput); }
  else setError(nameInput, false);

  const digits = phoneInput.value.replace(/\D/g,'');
  if (digits.length !== 11) { setError(phoneInput, true); problems.push(phoneInput); }
  else setError(phoneInput, false);

  if (!vacancySelect.value) { setError(vacancySelect, true); problems.push(vacancySelect); }
  else setError(vacancySelect, false);

  if (!consent.checked) { setError(consent, true); problems.push(consent); }
  else setError(consent, false);

  if (problems.length) {
    problems[0].focus({preventScroll:false});
    problems[0].scrollIntoView({behavior:'smooth', block:'center'});
  }
  return problems.length === 0;
}

function buildMessage(){
  const lines = [
    'Заявка с сайта',
    'Имя: ' + nameInput.value.trim(),
    'Телефон: ' + phoneInput.value.trim(),
    'Вакансия: ' + vacancySelect.value
  ];
  if (city.value) lines.push('Город/склад: ' + city.value);
  if (comment.value.trim()) lines.push('Комментарий: ' + comment.value.trim());
  return lines.join('\n');
}

function showSuccess(){
  formCard.classList.add('is-done');
  formCard.scrollIntoView({behavior: reduceMotion ? 'auto' : 'smooth', block:'center'});
}

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  if (!validate()) return;

  const fallback = document.getElementById('formFallback');
  if (fallback) fallback.hidden = true;

  const payload = {
    'Имя': nameInput.value.trim(),
    'Телефон': phoneInput.value.trim(),
    'Вакансия': vacancySelect.value,
    'Город': city.value || 'не указан',
    'Комментарий': comment.value.trim() || '—',
    'Страница': location.href,
    'Отправлено': new Date().toLocaleString('ru-RU'),
    // служебные поля FormSubmit
    _subject: 'Заявка с сайта: ' + nameInput.value.trim() + ' · ' + vacancySelect.value,
    _template: 'table',
    _captcha: 'false'
  };

  form.classList.add('is-sending');
  submitBtn.textContent = 'Отправляем…';

  try {
    if (CONFIG.endpoint) {
      // если сервис не ответил за 12 секунд — не держим посетителя в «Отправляем…»
      const controller = new AbortController();
      const timer = setTimeout(() => controller.abort(), 12000);
      let res;
      try {
        res = await fetch(CONFIG.endpoint, {
          method:'POST',
          headers:{'Content-Type':'application/json','Accept':'application/json'},
          body: JSON.stringify(payload),
          signal: controller.signal
        });
      } finally {
        clearTimeout(timer);
      }
      if (!res.ok) throw new Error('HTTP ' + res.status);
    } else {
      await new Promise(r => setTimeout(r, 700));
      console.info('[заявка]', payload);
    }
    showSuccess();
  } catch (err) {
    console.error(err);
    submitBtn.textContent = 'Отправить заявку';
    if (fallback) {
      fallback.hidden = false;
      fallback.scrollIntoView({behavior: reduceMotion ? 'auto' : 'smooth', block:'center'});
    }
  } finally {
    form.classList.remove('is-sending');
  }
});

/* обычная отправка формы (без JS-запроса) — резервный путь,
   если браузер/расширение блокирует AJAX-отправку */
const nativeSubmit = document.getElementById('nativeSubmit');
if (nativeSubmit) {
  nativeSubmit.addEventListener('click', () => {
    form.classList.remove('is-sending');
    submitBtn.textContent = 'Отправить заявку';
    form.submit();
  });
}

/* ---------- аккордеон: оставляем открытым только один ---------- */
const accs = document.querySelectorAll('.acc');
accs.forEach(acc => {
  acc.addEventListener('toggle', () => {
    if (!acc.open) return;
    accs.forEach(other => { if (other !== acc) other.open = false; });
  });
});
</script>
</body>
</html>
