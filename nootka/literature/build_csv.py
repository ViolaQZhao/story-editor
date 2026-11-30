import csv
SV="https://research.fs.usda.gov/silvics/"
FE="https://research.fs.usda.gov/feis/species-reviews/"
EF="https://linnet.geog.ubc.ca/Atlas/Atlas.aspx?sciname="
BK="https://biology.burke.washington.edu/herbarium/imagecollection/taxon.php?Taxon="
BC="https://www2.gov.bc.ca/gov/content/industry/forestry/managing-our-forest-resources/silviculture/stocking-standards/tree-species-compendium-index/"
BCTOL="https://www2.gov.bc.ca/assets/gov/farming-natural-resources-and-industry/forestry/tree-species-selection/tree_species_tolerance_comparisons.pdf"
BCSIL="https://www2.gov.bc.ca/assets/gov/farming-natural-resources-and-industry/forestry/tree-species-selection/tree_species_silvical_comparisons.pdf"
UTD="https://doi.org/10.2737/RDS-2016-0005"
KEH="https://www.friendsnorthcreekforest.org/uploads/6/8/5/3/6853956/joined_shannon_leigh_kehoe_report.pdf"
HAM="https://www.earthcorps.org/ftp/ECScience/Projects/Shoreline/Hamlin_Park_Test_Plot_Monitoring_Report-Final-2010.pdf"
def ef(n): return EF+n.replace(' ','%20')
def bk(n): return BK+n.replace(' ','%20')

C_SV={"sitka-spruce":"Harris, A.S. 1990. Picea sitchensis - Sitka spruce. In: Burns & Honkala (eds) Silvics of North America Vol.1, USDA Agric. Handbook 654",
"western-redcedar":"Minore, D. 1990. Thuja plicata - Western redcedar. In: Silvics of North America Vol.1, USDA Agric. Handbook 654",
"grand-fir":"Foiles, M.W., Graham, R.T., Olson, D.F. 1990. Abies grandis - Grand fir. In: Silvics of North America Vol.1, USDA Agric. Handbook 654",
"bigleaf-maple":"Minore, D. & Zasada, J.C. 1990. Acer macrophyllum - Bigleaf maple. In: Silvics of North America Vol.2, USDA Agric. Handbook 654",
"red-alder":"Harrington, C.A. 1990. Alnus rubra - Red alder. In: Silvics of North America Vol.2, USDA Agric. Handbook 654"}
C_FE={"picsit":"Griffith, R.S. 1992. Picea sitchensis. USDA FEIS","thupli":"Tesky, J.L. 1992. Thuja plicata. USDA FEIS","abigra":"Howard, J.L. & Aleksoff, K.C. 2000. Abies grandis. USDA FEIS",
"acemac":"Fryer, J.L. 2011. Acer macrophyllum. USDA FEIS","alnrub":"Uchytil, R.J. 1989. Alnus rubra. USDA FEIS","acecir":"Uchytil, R.J. 1989. Acer circinatum. USDA FEIS",
"holdis":"Fryer, J.L. 2010. Holodiscus discolor. USDA FEIS","rubspe":"Zouhar, K. 2019. Rubus spectabilis. USDA FEIS","rubpar":"Gucker, C. 2012. Rubus parviflorus. USDA FEIS",
"symalb":"McWilliams, J. 2000. Symphoricarpos albus. USDA FEIS","gausha":"Tirmenstein, D. 1990. Gaultheria shallon. USDA FEIS","mahner":"Tirmenstein, D.A. 1990. Mahonia nervosa. USDA FEIS",
"polmun":"Zouhar, K. 2015. Polystichum munitum. USDA FEIS","blespi":"Matthews, R.F. 1993. Blechnum spicant. USDA FEIS","hedhel":"Waggy, M.A. 2010. Hedera helix. USDA FEIS",
"rubspp":"Fryer, J.L. 2021. Rubus armeniacus, R. bifrons. USDA FEIS"}
C_EF="E-Flora BC (Klinkenberg, ed.), species page; ecological indicator text from Klinka et al. 'Indicator Plants of Coastal British Columbia'"
C_EFU="E-Flora BC species page, 'USDA Species Characteristics: Blooming Period' field"
C_EFG="E-Flora BC species page, description from The Illustrated Flora of British Columbia"
C_BK="Burke Herbarium Image Collection, University of Washington (species page 'Flowers' field; Washington flora)"
C_BCC="BC Ministry of Forests Tree Species Compendium (based on Klinka et al. 2000, Distribution and Synopsis of Ecological and Silvical Characteristics of Tree Species of BC)"
C_BCT="BC Ministry of Forests, Tree Species Tolerance Comparisons (Klinka et al. 2000)"
C_BCS="BC Ministry of Forests, Tree Species Comparisons - Silvical Characteristics (Table 6 in Klinka et al. 2000)"
C_UTD="McPherson, E.G., van Doorn, N.S., Peper, P.J. 2016. Urban Tree Database (RDS-2016-0005) / PSW-GTR-253, raw data file TS3_Raw_tree_data.csv"
C_KEH="Kehoe, S.L. 2014. Monitoring restoration success: evaluating plant species survival rates at North Creek Forest (Bothell, WA). UW Bothell BES 398 student report"
C_HAM="EarthCorps 2010. Hamlin Park Vegetation Study Final Report (Shoreline, WA)"

R=[]
def r(sp,tr,v,u,c,url,n): R.append([sp,tr,v,u,c,url,n])

# ---------------- Sitka spruce
s="Sitka spruce (Picea sitchensis)"
r(s,"young height growth per year","<10 (first two years); >50 thereafter","cm/yr",C_BCC,BC+"sitka-spruce","verified. 'Potential initial growth rate (<5 years)': class M. Forest/plantation potential, not urban.")
r(s,"young height growth per year","slow for first few years, then increases rapidly","qualitative",C_SV["sitka-spruce"],SV+"sitka-spruce","verified. Forest setting.")
r(s,"height at 50 years","~27 (average sites, SE Alaska, 50 yrs after reaching breast height)","m",C_SV["sitka-spruce"],SV+"sitka-spruce","verified. Forest setting, far north of Vancouver; not urban.")
r(s,"height at 50 years","site index (50 yr @ breast height) approaching 45 on most productive sites","m",C_BCC,BC+"sitka-spruce","verified. Upper bound for best hypermaritime forest sites; an urban street-edge site will be much lower.")
r(s,"drought tolerance","L (low) tolerance to water deficit; 'absent on very dry and moderately dry sites'","class L/M/H",C_BCC,BC+"sitka-spruce","verified. Same class in "+C_BCT+" (heat tolerance also L).")
r(s,"drought tolerance","avoids moisture-deficient and nutrient-deficient soils; characteristic of hypermaritime forests","qualitative",C_EF,ef("Picea sitchensis"),"verified. Vancouver (CWH dry maritime / urban) is outside its optimum, which is the outer coast.")
r(s,"shade tolerance","M (medium) tolerance to low light; survives under hardwood (black cottonwood, red alder) overstories","class L/M/H",C_BCC,BC+"sitka-spruce","verified. SOURCES CONFLICT: see next rows.")
r(s,"shade tolerance","shade-intolerant","qualitative",C_EF,ef("Picea sitchensis"),"verified. FEIS (Griffith 1992) also says shade-intolerant; Silvics (Harris 1990) says 'probably ... tolerant of shade' (more tolerant than Douglas-fir, less than hemlock). Treat as uncertain parameter (intermediate).")
r(s,"shade tolerance","more tolerant than Douglas-fir, less than western hemlock; 'probably can most accurately be classed as tolerant'","qualitative",C_SV["sitka-spruce"],SV+"sitka-spruce","verified.")
r(s,"flowering (pollen shedding) months","last week of April (south of range) to early June (NW of range); timing mainly temperature-driven","months",C_SV["sitka-spruce"],SV+"sitka-spruce","verified. Conifer: wind-pollinated, no nectar for hummingbirds. E-Flora (USDA field) gives 'Late Spring'.")
r(s,"windthrow / wind resistance","L (low) wind resistance; 'low resistance when exposed and in partially cut stands'; blowdown 'probably the most serious damaging agent' (Silvics)","class L/M/H",C_BCC+"; "+C_SV["sitka-spruce"],BC+"sitka-spruce","verified. Also insect risk H (white pine weevil attacks leaders) per BC compendium.")
r(s,"annual mortality of young planted trees","2011-12 cohort: 1 of 2 surviving; 2012-13 cohort: 8 of 12 surviving (67%) at spring 2014 inventory","count / %",C_KEH,KEH,"verified counts; % computed by me. Restoration planting after Himalayan blackberry removal, Bothell WA, ~1-2 growing seasons; tiny sample, student report, not an annual rate.")

# ---------------- Western redcedar
s="Western redcedar (Thuja plicata)"
r(s,"young height growth per year","initial growth potential class H: 'may be as high as for common douglas, western hemlock, or Sitka spruce'","class L/M/H",C_BCC,BC+"western-redcedar","verified. No cm/yr value given. Forest setting.")
r(s,"young height growth per year","0.5 (mean annual height growth of dominants in 40-60-yr-old pure second-growth stands, moist sites, W Washington)","m/yr",C_SV["western-redcedar"],SV+"western-redcedar","verified. This is a mean over 40-60 years, not juvenile growth; forest setting.")
r(s,"height at 50 years","site index (50 yr @ breast height) close to 35 on the most productive sites","m",C_BCC,BC+"western-redcedar","verified. Upper bound for best forest sites.")
r(s,"height at 50 years","~20-30 implied by 0.5 m/yr x 40-60 yrs for dominants","m",C_SV["western-redcedar"],SV+"western-redcedar","UNVERIFIED as a stated value: this is my arithmetic from the 0.5 m/yr mean, not a number printed in the source.")
r(s,"drought tolerance","M (medium) tolerance to water deficit; 'protection-requiring on dry and warm sites'; heat tolerance M","class L/M/H",C_BCC,BC+"western-redcedar","verified.")
r(s,"drought tolerance","partial shade is beneficial because drought and high soil temperature damage seedlings in full sunlight; exposed upper foliage of young trees often sunburns severely","qualitative",C_SV["western-redcedar"],SV+"western-redcedar","verified.")
r(s,"drought sensitivity (dieback)","widespread dieback began ~2015, peaked 2017-2018 on west side of Cascades from Willamette Valley to Vancouver; mortality strongly associated with multiple consecutive warm, dry May-September summers; recommends planting in cool, moist microclimates","qualitative",
  "USDA Forest Service Western Wildland Environmental Threat Assessment Center (2024). Western Redcedar Dieback fact sheet, summarizing Andrus et al. 2024, J. Biogeography doi:10.1111/jbi.14732",
  "https://research.fs.usda.gov/sites/default/files/2024-12/pnw-western_redcedar_fact_sheet_-_final.pdf","verified (fact sheet). Underlying paper not opened.")
r(s,"shade tolerance","H (high) tolerance to low light, comparable to Pacific silver fir","class L/M/H",C_BCC,BC+"western-redcedar","verified. Silvics: only Pacific silver fir, western hemlock and Pacific yew are more shade tolerant.")
r(s,"flowering (pollination) months","pollination usually March; as early as mid-February in mild coastal areas, as late as early April at higher elevations (Vancouver Island)","months",C_FE["thupli"],FE+"thupli","verified. Wind-pollinated; no nectar.")
r(s,"windthrow / wind resistance","M (medium) wind resistance; snow resistance L-M (low in coastal populations)","class L/M/H",C_BCC,BC+"western-redcedar","verified. Silvics/FEIS: windfirm on dry sites, often windthrown in wet environments.")
r(s,"browse risk","H (high) risk from deer and elk browsing at seedling and sapling stage","class L/M/H",C_BCC,BC+"western-redcedar","verified.")
r(s,"annual mortality of young planted trees","2011-12 cohort: 12 of 20 surviving (60%); 2012-13 cohort: 8 of 14 (57%) at spring 2014 inventory","count / %",C_KEH,KEH,"verified counts; % computed by me. ~1-2 growing seasons after planting; author notes many surviving cedars did not look established and expects more mortality. Student report, small sample.")

# ---------------- Grand fir
s="Grand fir (Abies grandis)"
r(s,"young height growth per year","79-89 (Vancouver Island and western Washington sites)","cm/yr",C_SV["grand-fir"],SV+"grand-fir","verified. 'Rapid early height growth nearly equals that of Douglas-fir'. Forest setting.")
r(s,"young height growth per year","low in the first 2 years, >50 thereafter","cm/yr",C_BCC,BC+"grand-fir","verified. Initial growth potential class M. Forest setting.")
r(s,"height at 50 years","trees 43 m tall at 50 years have been measured","m",C_SV["grand-fir"],SV+"grand-fir","verified. Exceptional/optimum sites, not typical.")
r(s,"height at 50 years","site index (50 yr @ breast height) approaching 40 on most productive coastal sites","m",C_BCC,BC+"grand-fir","verified. Upper bound.")
r(s,"drought tolerance","M (medium) tolerance to water deficit; 'protection-requiring on dry and warm sites'","class L/M/H",C_BCC,BC+"grand-fir","verified. FEIS (Howard & Aleksoff 2000): 'moderately drought tolerant'.")
r(s,"shade tolerance","L-M tolerance to low light: 'moderately tolerant in dry climates, intolerant in wet climates'","class L/M/H",C_BCC,BC+"grand-fir","verified. Silvics: in coastal BC similar to Sitka spruce; least shade-tolerant true fir in BC; initial survival and growth favoured by moderate overwood shade.")
r(s,"flowering (pollination) months","late March to mid-May at lower elevations of most coastal locations","months",C_SV["grand-fir"],SV+"grand-fir","verified. Wind-pollinated; no nectar.")
r(s,"windthrow / wind resistance","M (medium) wind resistance; low when exposed by heavy partial cuts; snow M","class L/M/H",C_BCC,BC+"grand-fir","verified.")
r(s,"annual mortality of young trees (natural seedlings)",">30% die in first season, additional ~10% in second season; seedlings 3 years old fairly well established; late-season losses mainly heat and drought","%",C_SV["grand-fir"],SV+"grand-fir","verified. Natural seedlings in forest, NOT planted nursery stock.")
r(s,"annual mortality of young planted trees","2011-12 cohort: 9 of 12 surviving (75%) at spring 2014 inventory","count / %",C_KEH,KEH,"verified counts; % computed by me. ~2 growing seasons; small sample, student report.")

# ---------------- Bigleaf maple
s="Bigleaf maple (Acer macrophyllum)"
r(s,"young height growth per year","1-2 m in one growing season (open-grown seedlings with adequate moisture and nutrients)","m/yr",C_SV["bigleaf-maple"],SV+"bigleaf-maple","verified. Potential rarely achieved in field (browse, competition); stump sprout clumps reached 5 m in 3 years.")
r(s,"young height growth per year","initial growth potential class H: up to 5 m in one growing season from stump sprouts","class / m",C_BCC,BC+"bigleaf-maple","verified. Sprouts, not planted seedlings.")
r(s,"young height growth (urban)","age since planting 0-10 yrs: median height 2.5 m (n=7, range 1.5-9.5); 10-20 yrs: median 12.0 m (n=3); 20-35 yrs: median 18.8 m (n=8)","m",C_UTD,UTD,"verified raw data; medians computed by me from Longview, WA (Pacific Northwest reference city) street/park trees. Small n. URBAN setting.")
r(s,"height at 50 years (urban)","age since planting 45-60 yrs: median height 20.0 m (n=4, range 17.5-26.0); 60+ yrs median 23.5 m (n=16)","m",C_UTD,UTD,"verified raw data; computed by me. Longview, WA urban trees. Best urban analogue found for any of the 16 species.")
r(s,"height at 50 years","no BC site index functions; 'probably similar to red alder'","qualitative",C_BCC,BC+"bigleaf-maple","verified. Silvics: most mature trees ~15 m tall and 50 cm dbh.")
r(s,"drought tolerance","L (low) tolerance to water deficit; 'like red alder, responds to drought by shedding its leaves'; heat tolerance M","class L/M/H",C_BCC,BC+"bigleaf-maple","verified. FEIS: limited by drought in the south of its range.")
r(s,"shade tolerance","L (low) tolerance to low light; 'moderately shade-tolerant in the early development stage'","class L/M/H",C_BCC,BC+"bigleaf-maple","verified. SOURCES DIFFER: FEIS (Fryer 2011) 'generally rated as moderately shade tolerant'; E-Flora/Klinka 'shade-intolerant'.")
r(s,"flowering months","March-June","months",C_BK,bk("Acer macrophyllum"),"verified. Insect-pollinated, flowers before/with leaves. E-Flora (USDA field): 'Mid Spring'. Silvics: from March at low elevations to June at high elevations/north.")
r(s,"windthrow / wind resistance","M (medium) wind resistance: 'high winds will break the boles rather than uproot trees'","class L/M/H",C_BCC,BC+"bigleaf-maple","verified. FEIS: deep-rooted, low windthrow susceptibility, but heavy epiphyte loads increase susceptibility.")
r(s,"storm failure reports (PNW)","391 failure reports, the most of any species in the Pacific Northwest Tree Failure Database (as of 2018)","count",
  "Rippey, C. 2018. After the Storm: disputing some common tree failure beliefs (presentation, UW Botanic Gardens). Pacific Northwest Tree Failure Database","https://botanicgardens.uw.edu/wp-content/uploads/sites/7/2018/12/Rippey-After-The-Storm-2018.pdf","verified. Raw counts, NOT rates: not normalized by how many bigleaf maples exist.")
r(s,"annual mortality of young trees (natural seedlings)","high percentage of seedling mortality from rodent predation and grazing by slugs and other invertebrates","qualitative",C_SV["bigleaf-maple"],SV+"bigleaf-maple","verified. No planted-tree mortality rate found.")

# ---------------- Red alder
s="Red alder (Alnus rubra)"
r(s,"young height growth per year",">=1 m first year on favourable sites; passes breast height (1.37 m) in year 2 on all but poorest sites; max >3 m/yr at ages 2-5","m/yr",C_SV["red-alder"],SV+"red-alder","verified. Forest setting.")
r(s,"height by age (good sites)","9 m at age 5, 16 m at age 10, 24 m at age 20","m",C_SV["red-alder"],SV+"red-alder","verified. Source text OCR shows 'in' but context (30 ft / 52 ft / 79 ft) confirms metres.")
r(s,"height at 50 years","site index base age 50: 18-37","m",C_SV["red-alder"],SV+"red-alder","verified. Douglas-fir and red alder reach same height at ~age 45 on average sites; conifers surpass alder after that.")
r(s,"height at 50 years","site index (50 yr @ breast height) close to 40 on productive sites","m",C_BCC,BC+"red-alder","verified.")
r(s,"longevity","matures at about 60-70 years; maximum age usually about 100 years","years",C_SV["red-alder"],SV+"red-alder","verified. Important for a 50-year model: alder canopy begins to senesce within the horizon.")
r(s,"drought tolerance","L (low) tolerance to water deficit; 'sheds leaves during acute summer water deficits'; heat L","class L/M/H",C_BCC,BC+"red-alder","verified. Silvics: needs >630 mm annual precipitation or access to groundwater; not common on droughty soils.")
r(s,"shade tolerance","L (low): 'a very intolerant, exposure-requiring species'","class L/M/H",C_BCC,BC+"red-alder","verified. Silvics: seedlings withstand partial shade a few years but die if not released.")
r(s,"flowering months","March-April","months",C_BK,bk("Alnus rubra"),"verified. Wind-pollinated catkins. FEIS: flowering begins Feb 19-May 4 across 17 OR/WA locations; late Feb to early May generally.")
r(s,"windthrow / wind resistance","M wind resistance ('high winds will break the boles rather than uproot'); snow L ('ice storm damage quite frequent')","class L/M/H",C_BCC,BC+"red-alder","verified. Silvics: windthrow not common (leafless in winter storms, intermingled roots).")
r(s,"storm failure reports (PNW)","252 failure reports, second most in Pacific Northwest Tree Failure Database (as of 2018)","count","Rippey, C. 2018. After the Storm (presentation). Pacific Northwest Tree Failure Database","https://botanicgardens.uw.edu/wp-content/uploads/sites/7/2018/12/Rippey-After-The-Storm-2018.pdf","verified. Counts, not rates.")
r(s,"annual mortality of young planted trees","'Survival and growth of planted seedlings are usually excellent'","qualitative",C_SV["red-alder"],SV+"red-alder","verified. No numeric rate.")

# ---------------- Vine maple
s="Vine maple (Acer circinatum)"
r(s,"young height growth per year","no value found","",'—',"","GAP. No juvenile growth rate found in FEIS or E-Flora.")
r(s,"mature height (proxy for height at 50 yrs)","1-8","m",C_EFG,ef("Acer circinatum"),"verified. Deciduous small tree or shrub, often layering into thickets.")
r(s,"drought tolerance","occurs on fresh to very moist, nitrogen-rich soils; plentiful on water-receiving sites","qualitative",C_EF,ef("Acer circinatum"),"verified. No explicit drought rating in source.")
r(s,"shade tolerance","shade-tolerant to shade-intolerant","qualitative",C_EF,ef("Acer circinatum"),"verified.")
r(s,"shade tolerance","classified by some authors as shade tolerant, but cover and frequency much lower under dense conifer overstories than under open overstories; more abundant under Douglas-fir than under hemlock or redcedar","qualitative",C_FE["acecir"],FE+"acecir","verified.")
r(s,"flowering months","March-June","months",C_BK,bk("Acer circinatum"),"verified. E-Flora (USDA field): 'Spring'. FEIS: flowers appear when leaves about half grown.")
r(s,"annual mortality of young planted trees","2011-12 cohort: 16 of 21 surviving (76%); 2012-13 cohort: 13 of 22 (59%)","count / %",C_KEH,KEH,"verified counts; % computed by me. Student report, ~1-2 seasons.")

# ---------------- Oceanspray
s="Oceanspray (Holodiscus discolor)"
r(s,"young height growth per year","no value found","",'—',"","GAP.")
r(s,"mature height","1-4","m",C_EFG,ef("Holodiscus discolor"),"verified.")
r(s,"drought tolerance","'highly drought tolerant'; reduces transpiration in drought","qualitative",C_FE["holdis"],FE+"holdis","verified.")
r(s,"drought tolerance","on very dry to moderately dry soils; 'characteristic of moisture-deficient sites'","qualitative",C_EF,ef("Holodiscus discolor"),"verified.")
r(s,"shade tolerance","shade-tolerant/intolerant; scattered to plentiful in open and open-canopy seral forests","qualitative",C_EF,ef("Holodiscus discolor"),"verified.")
r(s,"flowering months","June-August","months",C_BK,bk("Holodiscus discolor"),"verified. FEIS: full flowering late June or July, may continue into August. E-Flora (USDA field): 'Late Summer'.")
r(s,"annual mortality of young planted plants","2011-12 cohort: 20 planted, 'Lots!' present in 2014 (spreading)","count",C_KEH,KEH,"verified. Survival not quantifiable (>100%).")

# ---------------- Salmonberry
s="Salmonberry (Rubus spectabilis)"
r(s,"young growth / spread","within 2-3 years after establishment, rhizomes may spread up to ~50 m2 from the parent plant and canopy closure may be complete","m2",C_FE["rubspe"],FE+"rubspe","verified. Clonal spread, not height growth.")
r(s,"mature height","1-4","m",C_EFG,ef("Rubus spectabilis"),"verified.")
r(s,"drought tolerance","very moist to wet, nitrogen-rich soils; water-receiving and water-collecting sites","qualitative",C_EF,ef("Rubus spectabilis"),"verified. FEIS: unless soils are moist, seedlings may desiccate and die in high insolation.")
r(s,"shade tolerance","relatively high compared with other Rubus, but does not grow well in deep shade; seedlings establish best under moderate shade","qualitative",C_FE["rubspe"],FE+"rubspe","verified.")
r(s,"flowering months","March-June","months",C_BK,bk("Rubus spectabilis"),"verified. FEIS table: W Oregon/SW Washington March-June; Alaska April-July. E-Flora (USDA field): 'Early Spring'.")
r(s,"hummingbird use","pollinated primarily by insects and also hummingbirds; flowering appears to coincide with arrival of migrating rufous hummingbird","qualitative",C_FE["rubspe"],FE+"rubspe","verified. E-Fauna BC: small Anna's hummingbird breeding population on northern Vancouver Island associated with early-flowering salmonberry.")
r(s,"annual mortality of young planted plants","not planted in either cohort but 'Lots!' present (natural recruitment)","count",C_KEH,KEH,"verified.")

# ---------------- Thimbleberry
s="Thimbleberry (Rubus parviflorus)"
r(s,"young height growth per year","no planted-setting value found; post-fire sprouts averaged 0.6 cm/day for 60 days (N Idaho)","cm/day",C_FE["rubpar"],FE+"rubpar","verified but not transferable (post-fire, Idaho). GAP for planted settings.")
r(s,"mature height","1-2.5","m",C_EFG,ef("Rubus parviflorus"),"verified.")
r(s,"drought tolerance","most common in mesic forests and riparian areas","qualitative",C_FE["rubpar"],FE+"rubpar","verified.")
r(s,"shade tolerance","shade-tolerant/intolerant; very common in open-canopy forests and early-seral communities","qualitative",C_EF,ef("Rubus parviflorus"),"verified.")
r(s,"flowering months","April-July","months",C_BK,bk("Rubus parviflorus"),"verified. E-Flora (USDA field): 'Spring'.")
r(s,"annual mortality of young planted plants","2011-12 cohort: 27 planted, 'Lots!'; 2012-13: 7 planted, 'Lots!'","count",C_KEH,KEH,"verified. Spreading (>100%).")

# ---------------- Osoberry
s="Osoberry / Indian plum (Oemleria cerasiformis)"
r(s,"young height growth per year","no value found","",'—',"","GAP. No FEIS review exists for this species (FEIS URL returned 404).")
r(s,"mature height","1-5","m",C_EFG,ef("Oemleria cerasiformis"),"verified.")
r(s,"drought tolerance","summer-dry cool mesothermal climates on fresh to very moist, nitrogen-rich soils, often with fluctuating groundwater","qualitative",C_EF,ef("Oemleria cerasiformis"),"verified.")
r(s,"shade tolerance","shade-tolerant/intolerant; scattered in broad-leaved forests","qualitative",C_EF,ef("Oemleria cerasiformis"),"verified.")
r(s,"flowering months","February-April","months",C_BK,bk("Oemleria cerasiformis"),"verified. Earliest-flowering species in the palette. E-Flora (USDA field): 'Spring'. Hummingbird use NOT verified in any source opened.")
r(s,"annual mortality of young planted plants","2011-12 cohort: 2 planted, 'Lots!'; 2012-13 cohort: 20 of 20 surviving (100%)","count / %",C_KEH,KEH,"verified counts.")

# ---------------- Snowberry
s="Common snowberry (Symphoricarpos albus)"
r(s,"young height growth per year","no value found","",'—',"","GAP.")
r(s,"mature height","0.5-3","m",C_EFG,ef("Symphoricarpos albus"),"verified.")
r(s,"drought tolerance","habitat mesic to dry meadows, shrublands and forests","qualitative",C_EFG.replace("description","habitat text"),ef("Symphoricarpos albus"),"verified. No explicit tolerance class found.")
r(s,"shade tolerance","shade-tolerant/intolerant; scattered in coniferous forests, plentiful in broad-leaved forests","qualitative",C_EF,ef("Symphoricarpos albus"),"verified.")
r(s,"flowering months","May-August","months",C_BK,bk("Symphoricarpos albus"),"verified. FEIS: May-August, peak June-July (N Rockies). E-Flora (USDA field): 'Early Summer'.")
r(s,"annual mortality of young planted plants","2011-12 cohort: 13 of 24 surviving (54%); 2012-13 cohort: 8 of 16 (50%)","count / %",C_KEH,KEH,"verified counts; % computed by me.")

# ---------------- Salal
s="Salal (Gaultheria shallon)"
r(s,"young height growth per year","no value found","",'—',"","GAP.")
r(s,"mature height","mostly to 1.5, up to 3","m",C_EFG,ef("Gaultheria shallon"),"verified.")
r(s,"drought tolerance","grows on very dry to wet sites; on shallow droughty soils assumes a mat-like form","qualitative",C_FE["gausha"],FE+"gausha","verified.")
r(s,"shade tolerance","shade-tolerant/intolerant; often dominant in open-canopy conifer forests; 'absent or sporadic in the shaded understory of immature, closed-canopy stands'","qualitative",C_EF,ef("Gaultheria shallon"),"verified. Key for glade management.")
r(s,"flowering vs canopy cover","in a BC study only 8.7% of twigs flowered and no flowers were noted where canopy cover exceeded 33%","% canopy",C_FE["gausha"],FE+"gausha","verified. Strong candidate threshold for a 'flowering shrub cover vs canopy' rule.")
r(s,"flowering months","May-July","months",C_BK,bk("Gaultheria shallon"),"verified. FEIS: British Columbia June 12-July 4; Northwest May-July. E-Flora (USDA field): 'Mid Spring'.")
r(s,"hummingbird use","'some hummingbird use of flowers has also been reported' (citing Pojar 1975, Hummingbird flowers of BC, Syesis 8:25-28)","qualitative",C_FE["gausha"],FE+"gausha","verified (FEIS statement); Pojar 1975 not opened.")
r(s,"survival of planted plants","watered 1-2x/week for 2 seasons then unwatered: compost treatment fell to 50% in season 2 then partly resprouted; mulch treatment >=100% by season 3 (19 to 29 stems)","% survival",C_HAM,HAM,"verified. Shoreline, WA park, sandy acidic soils, fenced plots.")

# ---------------- Low Oregon grape
s="Low Oregon grape (Mahonia nervosa / Berberis nervosa)"
r(s,"young height growth per year","no value found","",'—',"","GAP.")
r(s,"mature height","10-60 (stems)","cm",C_EFG,ef("Mahonia nervosa"),"verified. FEIS: typically 4-24 in, exceptionally 2.1 m.")
r(s,"drought tolerance","moderately dry to fresh, nitrogen-medium soils on water-shedding sites","qualitative",C_EF,ef("Mahonia nervosa"),"verified. FEIS: some sites experience summer drought.")
r(s,"shade tolerance","tolerant of shade; can complete its life cycle even in dense Pacific Northwest forests","qualitative",C_FE["mahner"],FE+"mahner","verified. E-Flora/Klinka: shade-tolerant/intolerant, semi-open forests.")
r(s,"flowering months","April-May","months",C_BK,bk("Mahonia nervosa"),"verified. FEIS: Northwest March-June. E-Flora (USDA field): 'Mid Spring'.")
r(s,"survival of planted plants","Hamlin Park: compost treatment ~1/3 surviving after 3 seasons; mulch treatment >=100%. North Creek ('Oregon grape', species not specified): 17 of 20 and 6 of 6","% / count",C_HAM+"; "+C_KEH,HAM,"verified. Kehoe does not say which Oregon grape species.")

# ---------------- Coastal strawberry
s="Coastal strawberry (Fragaria chiloensis)"
r(s,"young growth / spread","no value found; spreads by runners rooting at nodes","qualitative",C_EFG,ef("Fragaria chiloensis"),"verified (qualitative). GAP for numeric rate.")
r(s,"drought tolerance","habitat: dry to mesic sand dunes and rocky coastal bluffs just above high tide","qualitative",C_EFG.replace("description","habitat text"),ef("Fragaria chiloensis"),"verified. No Klinka indicator text on E-Flora page.")
r(s,"shade tolerance","no explicit rating found; habitat is open dunes and bluffs","qualitative",C_EFG.replace("description","habitat text"),ef("Fragaria chiloensis"),"verified habitat text; no shade rating in source. GAP.")
r(s,"flowering months","April-June","months",C_BK,bk("Fragaria chiloensis"),"verified. E-Flora (USDA field): 'Early Spring'.")
r(s,"survival of planted plants","'Strawberry' (species not stated) 0 of 16 surviving (North Creek); woodland strawberry 0% after 3 seasons at Hamlin Park","count / %",C_KEH+"; "+C_HAM,KEH,"verified, but NEITHER is confirmed to be F. chiloensis (Hamlin = woodland strawberry, F. vesca).")

# ---------------- Western sword fern
s="Western sword fern (Polystichum munitum)"
r(s,"flowering","no flowers (fern); spores year-round on fronds","",C_BK,bk("Polystichum munitum"),"verified. FEIS: in Oregon fronds mature and spores nearing maturity by late July.")
r(s,"young growth","new fronds reach ~1 m by mid-May (western Washington)","m",C_FE["polmun"],FE+"polmun","verified. Seasonal frond growth, not plant spread.")
r(s,"drought tolerance","plentiful to dominant on water-receiving and colluvial sites; sporadic on water-shedding sites","qualitative",C_EF,ef("Polystichum munitum"),"verified. No explicit drought class.")
r(s,"drought sensitivity (die-off)","dieback observed in Puget Sound sites (oldest known: Seward Park, Seattle); cause unconfirmed; WSU lab testing roots for oomycetes (e.g. Phytophthora)","qualitative","WSU Urban Forest Health Lab, Sword Fern Dieback page","https://treehealth.wsu.edu/sword-fern-dieback/","verified. Search summaries of a 2021 Seward Park report said drought was not the primary cause; that report was not opened (UNVERIFIED).")
r(s,"shade tolerance","high tolerance for shade but can grow in the open; optimal growth under relatively low light; lower cover in dense shade (grows in light spots)","qualitative",C_FE["polmun"],FE+"polmun","verified. Western hemlock/sword fern association stands average 70-80% canopy cover.")
r(s,"survival of planted plants","Hamlin Park compost 92% after 3 seasons, mulch >100%; North Creek 36 planted -> 'Lots!', 28 of 28","% / count",C_HAM+"; "+C_KEH,HAM,"verified.")

# ---------------- Deer fern
s="Deer fern (Blechnum spicant / Struthiopteris spicant)"
r(s,"flowering","no flowers (fern); spores April-September","months",C_BK,bk("Blechnum spicant"),"verified.")
r(s,"drought tolerance","habitat: mesic to wet forests, peat bogs, streambanks and clearings","qualitative",C_EFG.replace("description","habitat text"),ef("Blechnum spicant"),"verified. No explicit class.")
r(s,"shade tolerance","shade tolerant; after disturbance forms dense clumps if tree regeneration is sparse, declines as shrub layer develops (20-25 yrs after logging)","qualitative",C_FE["blespi"],FE+"blespi","verified. SE Alaska context.")
r(s,"survival of planted plants","2011-12 cohort: 4 of 6 (67%); 2012-13 cohort: 9 of 14 (64%)","count / %",C_KEH,KEH,"verified counts; % computed by me.")

# ---------------- General urban tree mortality
s="All trees (general, urban)"
r(s,"annual mortality, planting cohorts, establishment (<=5 yrs)","median 6.6-7.0 (quartiles 3.96-5.02 to 9.33-10.43; range 1.25-68.47)","%/yr","Hilbert, D.R., Roman, L.A., Koeser, A.K., Vogt, J., van Doorn, N.S. 2019. Urban tree mortality: a literature review. Arboriculture & Urban Forestry 45(5):167-200","https://auf.isa-arbor.com/content/45/5/167/tab-figures-data","verified (Table 2). 56 studies, mostly street/yard trees, not PNW-specific. Mortality highest in first five years.")
r(s,"annual mortality, planting cohorts, post-establishment (>5 yrs)","median 2.76-3.76 (range 0.6-11.22)","%/yr","Hilbert et al. 2019, Arboriculture & Urban Forestry 45(5):167-200","https://auf.isa-arbor.com/content/45/5/167/tab-figures-data","verified (Table 2).")
r(s,"annual mortality, park trees","median 2.19 (range 1.28-3.10; only 2 studies)","%/yr","Hilbert et al. 2019, Table 3","https://auf.isa-arbor.com/content/45/5/167/tab-figures-data","verified. Tiny sample.")
r(s,"annual mortality assumed for W Washington/Oregon public trees","1% per year for first 5 years, 0.53% per year for next 35 years (23.4% over 40 years), from survey of regional municipal foresters","%/yr","McPherson, E.G. et al. 2002. Western Washington and Oregon Community Tree Guide: Benefits, Costs and Strategic Planting. USDA Forest Service Center for Urban Forest Research","https://www.fs.usda.gov/psw/topics/urban_forestry/products/5/CUFR_164_Western_WA_OR_Tree_Guide.pdf","verified. Modelling assumption, much lower than Hilbert et al. empirical medians.")
r(s,"establishment watering","newly planted trees need irrigation for about three years","years","McPherson et al. 2002, Western Washington and Oregon Community Tree Guide","https://www.fs.usda.gov/psw/topics/urban_forestry/products/5/CUFR_164_Western_WA_OR_Tree_Guide.pdf","verified.")
r(s,"establishment watering","water regularly for first three years (dry season May-October, start ~15 US gal/tree/week; 10-30 gal/week in dry conditions); establishment can take up to five years, monthly watering for 2 more years recommended","years / gal",
  "City of Portland Urban Forestry, How to care for trees","https://www.portland.gov/trees/planting-care/how-tree-care","verified. Agency guidance, not experimental evidence.")
r(s,"establishment watering","in Seattle, survival of transplanted trees approaches 100% when irrigated for 2 years; Seattle receives only 18% of annual rainfall May-September","% / years","Clark, J.R. & Kjelgren, R. 1990. Water as a limiting factor in the development of urban trees. Journal of Arboriculture 16(8):203","https://auf.isa-arbor.com/content/16/8/203","verified, but the ~100% figure is cited as personal communication/unpublished data within the paper. No study found that directly compares 2 vs 5 years of watering.")

# ---------------- Anna's hummingbird
s="Anna's hummingbird (Calypte anna)"
r(s,"nest height","commonly 1-3 m above ground (some higher, incl. reused rufous hummingbird nests); usually in deciduous shrubs and trees, also conifers such as Douglas-fir","m","Moran, A. & Fraser, D.F. 2015. Anna's Hummingbird. In Davidson et al. (eds) Atlas of the Breeding Birds of British Columbia 2008-2012. Bird Studies Canada","https://www.birdatlas.bc.ca/accounts/speciesaccount.jsp?sp=ANHU&lang=en","verified. BC source.")
r(s,"nest height","0.5-10 m (rarely to 20 m), on a horizontal branch","m","E-Fauna BC, Calypte anna species page","https://linnet.geog.ubc.ca/efauna/Atlas/Atlas.aspx?sciname=Calypte+anna","verified.")
r(s,"breeding season (BC)","courtship from January; nest building mid-winter; most eggs mid-February to April; nestlings mid-March to mid-August","months","E-Fauna BC, Calypte anna","https://linnet.geog.ubc.ca/efauna/Atlas/Atlas.aspx?sciname=Calypte+anna","verified. Nesting overlaps the Nov-Feb nectar gap.")
r(s,"winter food","nectar from native and exotic flowers (currants, manzanita, fuchsia, sage, columbine named); hawks insects; frequents warmer aspects with more early-blooming shrubs","qualitative","E-Fauna BC, Calypte anna","https://linnet.geog.ubc.ca/efauna/Atlas/Atlas.aspx?sciname=Calypte+anna","verified.")
r(s,"winter food","uses sapsucker wells for early morning and late evening feeding; hawks small insects even in winter in urban areas; females collect calcium from grout and paving","qualitative","Moran & Fraser 2015, BC Breeding Bird Atlas","https://www.birdatlas.bc.ca/accounts/speciesaccount.jsp?sp=ANHU&lang=en","verified. Range expansion likely assisted by non-native flowering plants and feeders.")
r(s,"habitat","most common in open habitats associated with humans; particularly successful in urban gardens and parks","qualitative","Moran & Fraser 2015, BC Breeding Bird Atlas","https://www.birdatlas.bc.ca/accounts/speciesaccount.jsp?sp=ANHU&lang=en","verified. Supports open edge / glade requirement.")
r(s,"range expansion driver","winter range expanded >700 km north in two decades; colonization associated with higher housing density and nectar feeders (Project FeederWatch, 17 yrs)","qualitative","Greig, E.I., Wood, E.M., Bonter, D.N. 2017. Winter range expansion of a hummingbird is associated with urbanization and supplementary feeding. Proc. R. Soc. B 284:20170256","https://doi.org/10.1098/rspb.2017.0256","verified (abstract via Europe PMC).")

# ---------------- Winter-flowering plants used by Anna's
WS="Winter-flowering plant for Anna's hummingbird"
ISC="Invasive Species Council of Metro Vancouver. 2020. Metro Vancouver Invasive Plant Prioritization Rankings (August 2020)"
ISCU="https://iscmv.ca/docs/Metro_Vancouver_Invasive_Plant_Prioritization_Rankings_August_2020_(website).pdf"
wsu="WSU King County Extension Master Gardener Tip Sheet #10: Choosing Winter Flowering Shrubs"
wsuu="https://extension.wsu.edu/king/mg-home/gardening-resources/tip-sheets/tip-sheet-10"
osu="Oregon State University Extension, 'Winter-blooming shrubs add color and fragrance to Pacific Northwest gardens'"
osuu="https://extension.oregonstate.edu/es/node/117431/printable/print"
st="Easton, V. Winter plants that please the hummingbirds. The Seattle Times (date not shown on page)"
stu="https://www.seattletimes.com/life/lifestyle/winter-plants-that-please-the-hummingbirds/"
vs="Minter, B. Plants for winter colour and feeding wildlife. Vancouver Sun (date not captured)"
vsu="https://vancouversun.com/homes/gardening/brian-minter-plants-for-winter-colour-and-feeding-wildlife"
r("Mahonia x media ('Charity', 'Winter Sun', 'Arthur Menzies') - non-native hybrid",WS+": flowering period and use","late autumn into winter; 'visited by overwintering hummingbirds'","months",wsu+"; "+st+"; "+vs,wsuu,"verified (extension + press). Not on "+ISC+" (absence is not an assessment of safety). Strongest-supported winter nectar plant.")
r("Camellia sasanqua - non-native",WS+": flowering period and use","blooms in the middle of winter; 'provide sustenance for overwintering Anna's hummingbirds'; 'a magnet for hummingbirds' (Vancouver)","months",osu+"; "+vs,osuu,"verified (extension + press). Not on ISCMV 2020 list.")
r("Arbutus unedo (strawberry tree) - non-native",WS+": use","named among winter-bloomers that feed Anna's hummingbirds (Seattle)","qualitative",st,stu,"verified (press only). Bloom months not stated in the source I opened (search summary said Sept-Dec: UNVERIFIED). Not on ISCMV 2020 list.")
r("Grevillea victoriae - non-native",WS+": flowering period and use","can bloom September through April once established; attractive to hummingbirds and bees","months",osu,osuu,"verified (extension). Hardiness in Vancouver not assessed here. Not on ISCMV 2020 list.")
r("Ribes malvaceum (chaparral currant) - non-native to BC (California)",WS+": flowering period and use","blooms December through March, two months earlier than Ribes sanguineum; attracts hummingbirds","months",osu,osuu,"verified (extension). Not on ISCMV 2020 list.")
r("Ribes sanguineum (red-flowering currant) - NATIVE",WS+": flowering period and use","flowers February-June (Washington flora); 'late winter and early spring flowers ... attract overwintering hummingbirds'","months",C_BK+"; "+wsu,bk("Ribes sanguineum"),"verified. Native option closest to the winter gap; Seattle Times says it bursts into bloom in March. E-Flora/Klinka: shade-intolerant, moisture-deficient sites. North Creek planting: 4 of 10 surviving (Kehoe 2014).")
r("Viburnum x bodnantense ('Dawn', 'Pink Dawn') - non-native",WS+": flowering period","produces pink flowers 'often throughout the entire winter'; Pink Dawn 'now' in bloom and continuing until April (Vancouver Sun; article date not captured)","months",wsu+"; "+vs,wsuu,"verified bloom period. Hummingbird use NOT explicitly stated in sources opened: UNVERIFIED. Not on ISCMV 2020 list.")
r("Jasminum nudiflorum (winter jasmine) - non-native",WS+": flowering period","described as 'now opening' in a Vancouver winter-garden column (article date not captured)","months",vs,vsu,"verified bloom. Hummingbird use UNVERIFIED. Not on ISCMV 2020 list.")
r("Sarcococca confusa / S. ruscifolia (sweetbox) - non-native",WS+": flowering period","flowers in darkest part of year, sometimes before Christmas; tolerates shade and dry shade","months",osu,osuu,"verified bloom. Hummingbird use UNVERIFIED (small, mainly scented flowers). Not on ISCMV 2020 list.")
r("Erica carnea (winter heath) - non-native",WS+": flowering period","many varieties bloom throughout the winter; best in full sun","months",wsu,wsuu,"verified bloom. Hummingbird use UNVERIFIED in sources opened. Not on ISCMV 2020 list.")
r("Oemleria cerasiformis (osoberry) - NATIVE (in palette)",WS+": flowering period","February-April","months",C_BK,bk("Oemleria cerasiformis"),"verified bloom. Hummingbird use UNVERIFIED. Earliest bloomer in current palette; does not cover Nov-Jan.")
r("Hedera helix (English ivy) - INVASIVE, do not plant",WS+": note","adult plants flower in fall (late Aug-late Nov in Europe); PNW floras disagree (one PNW report: fall; local flora: May-June)","months",C_FE["hedhel"],FE+"hedhel","verified. Listed on ISCMV 2020 ranking (78%). Mentioned only because fall/winter ivy bloom may be an existing nectar source near the site.")
r("Invasive status check",WS+": BC invasive lists","ISCMV 2020 ranking lists Himalayan blackberry (82%), English ivy (78%), Clematis vitalba (74%), evergreen blackberry (72%), spurge laurel (64%), English holly (62%), cherry laurel (54%); none of the winter-flowering ornamentals above appear","list",ISC,ISCU,"verified. Absence from this list does not prove non-invasiveness.")

# ---------------- Steller's jay
s="Steller's jay (Cyanocitta stelleri)"
r(s,"nest height","usually 2.4-4.6 m (8-15 ft) above ground on a horizontal branch near the trunk of a young conifer; sometimes hardwood, shrub or cavity","m","Timossi, I.C. & Barrett, R.H. 1995. Habitat suitability models for use with ARC/INFO: Steller's jay. CWHR Tech. Report No. 22, California Dept. of Fish and Game (citing Harrison 1978)","https://nrm.dfg.ca.gov/FileHandler.ashx?DocumentID=7127","verified. California-based model.")
r(s,"nest height","usually 10-30 ft (~3-9 m) above ground, sometimes lower or much higher; tree usually coniferous, sometimes deciduous tree or shrub","ft","National Audubon Society Guide to North American Birds, Steller's Jay (adapted from Kaufman, Lives of North American Birds)","https://www.audubon.org/field-guide/bird/stellers-jay","verified.")
r(s,"nest height relative to tree","nests roughly halfway up the tree (nest height/tree height ~0.53-0.56); nest trees 3.3-36.6 m tall; nest sites similar in suburban Seattle and Olympic Peninsula","ratio / m","Vigallon, S.M. & Marzluff, J.M. 2005. Abundance, nest sites, and nesting success of Steller's jays along a gradient of urbanization in western Washington. Northwest Science 79(1):22-27","https://kipdf.com/abundance-nest-sites-and-nesting-success-of-steller-s-jays-along-a-gradient-of-u_5aea63077f8b9a557a8b4572.html","UNVERIFIED numbers: from search-result summaries; the full text page returned 403/404 when opened. The qualitative abstract (nest sites similar across areas; suburban nests rarely successful) was seen in the search result text.")
r(s,"nesting success vs urbanization","nests in exurban/wildland Olympic Peninsula forests frequently successful; suburban Seattle nests rarely successful (search summary: 5 of 6 vs 1 of 9)","count","Vigallon & Marzluff 2005, Northwest Science 79(1):22-27","https://kipdf.com/abundance-nest-sites-and-nesting-success-of-steller-s-jays-along-a-gradient-of-u_5aea63077f8b9a557a8b4572.html","Qualitative statement seen in abstract text; the 5/6 vs 1/9 counts are UNVERIFIED.")
r(s,"habitat use (edges, fragmentation)","20 of 25 radio-tagged jays concentrated use in areas with many vegetation patches or extensive forest/non-forest edge; jays in complex-shaped patches most likely to fledge young","qualitative","Marzluff, J.M., Millspaugh, J.J., Hurvitz, P., Handcock, M.S. 2004. Relating resources to a probabilistic measure of space use: forest fragments and Steller's jays. Ecology 85(5):1411-1427","https://handcock.github.io/publication/ruf/marzluffmillspaughhurtitzhandcock2004.pdf","verified. Western Washington. Edge/landscape scale analysed at 12.6 ha.")
r(s,"habitat (BC)","bird of coniferous and mixed coniferous-deciduous forests; on BC coast most abundant below 250 m in CWH zone; associated with patchy or fragmented forest; benefits from fires and selective harvesting","qualitative","Thomas, I. & Jardine, C. 2015. Steller's Jay. In Davidson et al. (eds) Atlas of the Breeding Birds of British Columbia 2008-2012","https://www.birdatlas.bc.ca/accounts/speciesaccount.jsp?sp=STJA&lang=en","verified. Not of conservation concern; populations increased since 1970s.")
r(s,"canopy cover","no nest-site canopy-cover threshold found; Sierra Nevada counts: 46 birds open canopy vs 41 closed-canopy mixed conifer; 37 open vs 12 closed red fir (Beedy 1981)","birds per survey","Timossi & Barrett 1995, CWHR Tech. Report 22","https://nrm.dfg.ca.gov/FileHandler.ashx?DocumentID=7127","verified. GAP: no tree-size (DBH) or canopy-cover threshold for nesting found in any source opened.")
r(s,"breeding season","late March to early July, peak April-May; clutch usually 4 (2-6); incubation ~16 days","months","Timossi & Barrett 1995, CWHR Tech. Report 22","https://nrm.dfg.ca.gov/FileHandler.ashx?DocumentID=7127","verified.")
r(s,"diet","about two-thirds plant (seeds, nuts, berries) and one-third animal; also eats birds' eggs","qualitative","Audubon Guide to North American Birds, Steller's Jay","https://www.audubon.org/field-guide/bird/stellers-jay","verified. FEIS (Waggy 2010) lists Steller's jay among birds that disperse English ivy seed: a jay-ivy link worth modelling.")

# ---------------- English ivy
s="English ivy (Hedera helix / H. hibernica) - invasive"
r(s,"shoot growth rate (BC)","forest-floor shoots grew on average 22 cm per month; shoots on host trees 17 cm per month (growing season, 14 near-urban parks, Greater Victoria)","cm/month","Larocque, K.L. 2010. Blurred park boundaries and the spread of English ivy (Hedera helix L.): case studies from Greater Victoria, BC. MSc thesis, University of Victoria","https://dspace.library.uvic.ca/items/68813ac5-a121-4095-86d6-fb5321017f5a","verified (abstract). Best local numeric spread figure found. Invasion starts at park edges next to residential areas; also windthrown edges and slight canopy gaps.")
r(s,"growth rate (Vancouver)","'grows about a metre a year' in Stanley Park; ~8,000 trees, shrubs and stumps hand-stripped by SPES volunteers since 2009","m/yr","Vancouver Sun, 'Stamping out Stanley Park invaders' (Stanley Park Ecology Society)","https://vancouversun.com/news/metro/stamping-out-stanley-park-invaders","verified (press; no method).")
r(s,"climbing rate","can climb as much as 10 m (30 ft) per year","m/yr","No Ivy League (Portland, OR), 'English Ivy Description', in Oregon Dept. of Agriculture English Ivy Forum 2016 resource packet","https://www.oregon.gov/oda/weeds/meetings/Documents/English%20Ivy%20Forum%202016/EnglishIvyManagementResourcePacket.pdf","verified (practitioner source; repeated in Ajuronline 2015 paper).")
r(s,"re-invasion after removal","initial pulling typically leaves 2-6% cover a year later; nearly all sites need a second clearing, then annual or bi-annual maintenance; initial clearing 300 to well over 1,000 person-hours/acre, follow-up 20-60 h/acre","% cover / hours","No Ivy League / TNC figures, in ODA English Ivy Forum 2016 packet","https://www.oregon.gov/oda/weeds/meetings/Documents/English%20Ivy%20Forum%202016/EnglishIvyManagementResourcePacket.pdf","verified.")
r(s,"windthrow link","added weight of vines makes infested trees susceptible to blow-over, especially in winter storms; loss of host vigour within a few years, death a few years later","qualitative","No Ivy League, in ODA English Ivy Forum 2016 packet","https://www.oregon.gov/oda/weeds/meetings/Documents/English%20Ivy%20Forum%202016/EnglishIvyManagementResourcePacket.pdf","verified (qualitative, no rate).")
r(s,"habitat / shade","grows from full shade to full sun; juvenile form in shade, adult (flowering) form in sun; threat to nearly all PNW coastal forest types below 900 m; in PNW mainly deciduous/mixed forests with bigleaf maple, red alder","qualitative",C_FE["hedhel"],FE+"hedhel","verified.")

# ---------------- Himalayan blackberry
s="Himalayan blackberry (Rubus armeniacus) - invasive"
r(s,"cane growth / spread","canes may grow up to 7 m in a single season; a single stem cutting produced a thicket 5 m in diameter in 2 years (Australia); root-rhizome systems up to ~10 m long","m",C_FE["rubspp"],FE+"rubspp","verified. PNW (not Vancouver-specific). GAP: no Vancouver-area spread rate found.")
r(s,"canopy cover threshold","most common under open canopies; does not persist under closed canopies; sites with it averaged 30% canopy cover (range 0-88%) in Willamette Valley/W Cascades; seedlings need >=45% sunlight (Australia)","% canopy",C_FE["rubspp"],FE+"rubspp","verified. Key for glade management: opening the canopy raises blackberry risk.")
r(s,"seed production","7,000-13,000 seeds/m2 in thickets; good crops nearly every year; little fruit in dense shade; seedlings take 3 years to flower","seeds/m2",C_FE["rubspp"],FE+"rubspp","verified.")
r(s,"distribution BC","sea level to 654 m in BC; most widespread in CWH zone; considered noxious/invasive in BC","qualitative",C_FE["rubspp"],FE+"rubspp","verified. ISCMV 2020 ranking: 82% (highest-ranked plant listed).")

# ---------------- Windthrow / storm damage
s="Windthrow / storm damage (Vancouver / PNW)"
r(s,"major storm event (Vancouver)","15 Dec 2006 windstorm leveled 41 ha of Stanley Park forest; >10,000 trees and sections of fallen trees removed; 15,000 trees and shrubs replanted","ha / count","City of Vancouver, 'After the Stanley Park windstorm'","https://vancouver.ca/parks-recreation-culture/stanley-park-restoration.aspx","verified. One extreme event; not a rate for young trees.")
r(s,"storm frequency (Seattle)","110 King County storms recorded by NOAA in last 30 years; only 6 Seattle storms with winds over 50 kt","count / 30 yrs","Rippey, C. 2018. After the Storm (presentation, PNW Tree Failure Database)","https://botanicgardens.uw.edu/wp-content/uploads/sites/7/2018/12/Rippey-After-The-Storm-2018.pdf","verified. Could seed a storm-event probability (~6/30 yrs for >50 kt in Seattle).")
r(s,"failure counts by species","PNW Tree Failure Database counts: bigleaf maple 391, red alder 252, Douglas-fir 92, madrone 90, black cottonwood 83, western hemlock 38, western redcedar 32; 37% of failed trees rated 'good' condition","count","Rippey 2018, PNW Tree Failure Database","https://botanicgardens.uw.edu/wp-content/uploads/sites/7/2018/12/Rippey-After-The-Storm-2018.pdf","verified. Not normalized by population; mostly mature trees. GAP: no windthrow RATE for young urban trees in PNW found.")
r(s,"database description","PNW Tree Failure Database: >1,800 reports since May 2015 (incl. Vancouver and Victoria BC), records species, DBH, height, failed part; not yet enough data for species failure profiles","qualitative","Washington DNR Tree Link (Rippey, C.) 2018. Introducing the PNW Tree Failure Database","https://dnrtreelink.wordpress.com/2018/08/10/introducing-the-pnw-tree-failure-database/","verified. Possible future data source.")

with open('/workspace/nootka-literature/nootka_literature.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(["species","trait","value_or_range","unit","source_citation","url","note"]); w.writerows(R)
print(len(R))
