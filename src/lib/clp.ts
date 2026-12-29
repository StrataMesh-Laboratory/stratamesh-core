// Reconstructed from tracked OS bundle functions O/he/ge/_e (2f9568b).
const LOCUS={name:"Lisboa", lat:38.722252, lon:-9.139337, tz:"Europe/Lisbon"};
const SYNODIC_MONTH=29.530588853, EPOCH=Date.UTC(2000,0,6,18,14,0);
function solarDay(date:Date){return Math.floor((date.getTime()-Date.UTC(date.getUTCFullYear(),0,1))/864e5)+1;}
function season(day:number){return day<80?"inverno":day<172?"primavera":day<266?"verao":day<355?"outono":"inverno";}
export function clpStamp(input:Date|string|number=new Date()){
 const date=input instanceof Date?input:new Date(input), day=solarDay(date), phase=((date.getTime()-EPOCH)/864e5)%SYNODIC_MONTH, age=phase<0?phase+SYNODIC_MONTH:phase, lunarDay=Math.floor(age)+1, s=season(day), iso=date.toISOString();
 const upper={inverno:"INVERNO",primavera:"PRIMAVERA",verao:"VERÃO",outono:"OUTONO"}[s];
 const civil=`PPC-${LOCUS.name} D${String(day).padStart(3,"0")} L${String(lunarDay).padStart(2,"0")} ${upper}`;
 return {iso,locus:LOCUS.name,lat:LOCUS.lat,lon:LOCUS.lon,solarDay:day,lunarAge:Number(age.toFixed(3)),lunarDay,season:s,civil};
}
export function clpLabel(stamp:ReturnType<typeof clpStamp>,_lang:"pt"|"en"){return stamp.civil;}
