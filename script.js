// places for each city
const cityPlaces = {

Hyderabad: [
"Gachibowli",
"Hitech City",
"Kukatpally",
"Secunderabad",
"Begumpet"
],

Mumbai: [
"Andheri",
"Bandra",
"Dadar",
"Powai",
"Navi Mumbai"
],

Delhi: [
"Connaught Place",
"Karol Bagh",
"Rohini",
"Saket",
"Dwarka"
],

Bangalore: [
"Whitefield",
"Electronic City",
"Indiranagar",
"BTM Layout",
"Yelahanka"
],

Chennai: [
"T Nagar",
"Velachery",
"Anna Nagar",
"Tambaram",
"OMR"
]

};


// when city changes → update places dropdown
document.getElementById("citySelect").addEventListener("change", function(){

const city=this.value;
const placeSelect=document.getElementById("placeSelect");

placeSelect.innerHTML='<option value="">-- Select Place --</option>';

if(cityPlaces[city]){
cityPlaces[city].forEach(place=>{
const opt=document.createElement("option");
opt.value=place;
opt.textContent=place;
placeSelect.appendChild(opt);
});
}

});


// form submit
document.getElementById("cityForm").addEventListener("submit", function(e){

e.preventDefault();

const city=document.getElementById("citySelect").value;
const place=document.getElementById("placeSelect").value;
const output=document.getElementById("cityOutput");

if(city && place){

output.innerHTML =
"🚑 AI Traffic Clearance Activated in <strong>"+city+
"</strong><br>📍 Location: <strong>"+place+"</strong><br>🚦 Analysing traffic & ambulance detection...";

output.style.opacity="1";
}

});
