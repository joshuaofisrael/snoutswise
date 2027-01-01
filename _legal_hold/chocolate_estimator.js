/* PRESERVED 2027-01 legal gate: prior dog-ate-chocolate dose estimator.
 * Held behind LEGAL_HOLD_CHOCOLATE_ESTIMATOR in _legal_holds.py.
 * Do not serve this file from production while the hold is active.
 */
(function(){var C={cocoa:28.5,baking:15.5,dark:5.6,milk:2.3,white:0.04};
var w=document.getElementById('cw'),wu=document.getElementById('cwu'),t=document.getElementById('ct'),pc=document.getElementById('cpct'),a=document.getElementById('ca'),au=document.getElementById('cau'),o=document.getElementById('cout'),pr=document.getElementById('pctrow');
function run(){pr.hidden=t.value!='pct';var kg=(+w.value||0)*(wu.value=='lb'?0.4536:1),g=(+a.value||0)*(au.value=='oz'?28.35:1);
if(!kg||!g){o.innerHTML='Enter your dog\'s weight and the amount eaten.';return}
var c=t.value=='pct'?15.5*Math.min(100,Math.max(0,+pc.value||0))/100:C[t.value],d=g*c/kg,msg;
if(d<20)msg='This is below the roughly 20 mg/kg level at which Merck says mild signs can appear, but individual dogs vary and the label may be inaccurate. <b>Call your vet for advice.</b>';
else if(d<40)msg='<b>Mild signs possible</b> (vomiting, diarrhea, increased thirst) at around 20 mg/kg and above. <b>Call your vet now.</b>';
else if(d<60)msg='<b>Heart effects possible</b>: Merck lists cardiotoxic effects at 40 to 50 mg/kg. <b>Call your vet or emergency vet now.</b>';
else msg='<b>Seizure range</b>: Merck says seizures can occur at 60 mg/kg or more. <b>This is an emergency: go to a vet now.</b>';
o.innerHTML='Estimated dose: <b>'+Math.round(d)+' mg of methylxanthines per kg</b> of body weight. '+msg}
[w,wu,t,pc,a,au].forEach(function(e){e.addEventListener('input',run);e.addEventListener('change',run)});run()})();
