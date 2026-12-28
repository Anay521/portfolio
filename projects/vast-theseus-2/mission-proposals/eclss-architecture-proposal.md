# ECLSS Architecture Proposal

[PDF version](pdf/eclss-architecture-proposal.pdf) · [Back to index](../README.md)

---

**Environmental Control & Life Support Systems**

**Architecture Proposal**

Human Factors

Virginia Aerospace Science and Technology Scholars

Dr. Tyiesha Gainey

July 30, 2025

**Introduction**

The establishment of an Environmental Control and Life Support System, or ECLSS, is a significant step in sustaining human life in Mars habitats. The Advancing the Research and Understanding of Areology mission, or ARUnA for short, requires that a human crew of six reside on Mars's surface for approximately 504 days. To ensure that the crew remains healthy both in transit and on Mars and that the environment they will live in remains sterile, the ECLSS must include various systems to produce necessary elements such as clean air, oxygen, water, and heat. This proposal will cover the systems and methods for oxygen production, air revitalization, water production, and thermal control; how each of these systems will work synchronously; and the cost, mass, and power budget for the ECLSS.

**Air Systems**

The ARUnA habitat will have two main air systems: the Oxygen Generation Assembly, or OGA, and the Air Revitalization System. The OGA, which is currently used on the International Space Station, will generate the oxygen that the astronauts will need to breathe. This is chosen because the International Space Station has used these systems for many years, proving that they are able to sustain a long-term habitat. The system uses water and flows electricity in a process called electrolysis to split the water into its respective molecules, hydrogen and oxygen (Marshall Space Flight Center, 2004). Electrolysis was the ideal method for oxygen generation due to its proven viability and the availability of water to resupply the system. It produces oxygen, creates a usable byproduct, hydrogen, and consumes a resource that the crew can resupply through in-situ resource utilization.

There will also be an additional emergency system, which consists of a five cubic meter, pressurized oxygen tank that stores around 5000 liters of air. This system is in place in case of failure of the OGA. It will provide enough oxygen for the crew to have enough time to repair the oxygen generation system or prepare for an emergency escape in case of a catastrophic failure.

In order to clean the air and make it breathable, the system will utilize the Air Revitalization System. This system will filter the carbon dioxide from the air and clean out particles to return the air to a breathable state. It will use a combination of a charcoal bed, a catalytic oxidizer, and a lithium hydroxide bed to clean the air, similar to the processes in the International Space Station, or the ISS. It will additionally use a 4-bed CO₂ Scrubber Molecular Sieve to remove carbon dioxide (Marshall Space Flight Center, 2017). First, the air flows through the charcoal bed and then splits. Some air becomes output, and some flows through the catalytic oxidizer and later, the lithium hydroxide (Sezen, n.d.). The charcoal bed is then used to remove high molecular weight particles, which are volatile organic compounds from the air, such as benzene, which can be carcinogenic.

To prevent contaminants from leaking out of the carbon bed and remove smaller organic compounds that are left, the air runs through a heating element and then a catalytic oxidizer. The catalytic oxidizer promotes oxidation, which breaks apart the organic compounds into carbon dioxide and water through a catalyst that reduces the activation energy for the reaction, allowing it to happen at lower temperatures (Environmental Protection Agency, 2025). Lastly, the air from the catalytic oxidizer passes through a lithium hydroxide bed, which reacts with toxic gases produced as byproducts from the combustion of halogen-, nitrogen-, and sulfur-containing organics, removing them from the air. The lithium hydroxide bed also naturally reacts with carbon dioxide and removes it from the air, allowing it to act as a secondary carbon dioxide removal system as a backup system (Ahmadi et al., 2023).

Once the charcoal bed saturates, it can regenerate using a vacuum and heating, returning to a usable state so it does not have to be replaced (Sezen, n.d.). The crew will not need to replace the lithium hydroxide bed as they can last for up to six years (Johnson & Williams, 2007). If the bed needs replacement, the crew will dispose of it by discarding it along with other trash. This trash will then go to the trash compactor. The storage will contain the additional replacement lithium hydroxide beds as a precaution. The 4-bed CO₂ Scrubber, which is an upgraded version of the Carbon Dioxide Removal Assembly used on the ISS, will handle the removal of the carbon dioxide (Cmairk & Knox, 2019). The system removes carbon dioxide using sorbent beds with two sides: one to absorb water and one to absorb carbon dioxide. Two of the beds absorb the water by flowing air into the water-absorbent side. The system removes carbon dioxide by directing air through two beds that expose the carbon-dioxide-absorbing side. Once the water-absorbing beds saturate, the beds switch roles, with the water-absorbing beds having air flow to the carbon-absorbing side and the carbon-absorbing bed having air flow to the water-absorbing side. The bed that does not have air flowing through the carbon dioxide removal side will be exposed to a vacuum and heated to remove that carbon dioxide, while air runs through the water removal side that is not in use to add water back to the air (NASA, n.d.). Finally, air will flow through a high-efficiency particulate filter, which can remove at least 99.97% of dust, pollen, mold, bacteria, and any airborne particles with a size of 0.3 microns.

This system is in place as a final layer to make sure the air is fully cleaned and safe for the crew to breathe. This additionally works to remove any harmful Martian dust that remains in the air (*What Is a HEPA?*, n.d.). The crew will clean the filter once it becomes too dirty to use and replace it after cleaning is no longer effective. The crew will dispose of the filter with regular trash. The combination of the oxygen removal system, air revitalization system, 4-bed CO₂ Scrubber, and high-efficiency particulate filter will effectively work together to remove contaminants, particles, and carbon dioxide from the air while also producing oxygen for the astronauts to breathe.

**Water Systems**

The water systems will work together to collect and recycle water from waste. These systems will be the Water Recovery System (WRS), the Water Processor Assembly (WPA), the Urine Processor Assembly (UPA), and the Brine Processor Assembly (BPA). The WRS collects wastewater from personal hygiene, humidity, urine, and any other process that results in nonpotable water and sends it to the WPA, where it can transform into drinkable water. The UPA works by processing pretreated water into the system with chromium trioxide and sulfuric acid that prevent microbe growth and react with urea to turn it into ammonia (Carter et al., 2015). A tank will store this water until there is enough to run a cycle of the UPA system. Low-pressure vacuum distillation will then recover the water (Gaskill, 2023). This device is a rotating centrifuge, which creates a low-pressure environment to evaporate the urine. The vapor is then compressed and condensed into usable wastewater for the WPA to process (Carter et al., 2015). The UPA process and interactions with the wastewater are visible in Figure 1.

**Figure 1**

*Urine Processor Assembly Schematic*

![ECLSS Architecture Proposal: image2](images/eclss-architecture-proposal-image2.jpg)



*Note.* Process and filtration of wastewater: The UPA system is broken up into individual segments, with the inclusion of BPA and visible pathways of water throughout the filtration process. From *45th*

*International Conference on Environmental Systems*, by NASA, 2015.

(https://ntrs.nasa.gov/api/citations/20150019535/downloads/20150019535.pdf).

Copyright 2015 by NASA.

This distillation process leaves the user with a remaining urine brine that is then processed through the BPA to extract the remaining reclaimable water. The BPA pushes the brine through a membrane, then blows it dry with air to evaporate the water. The WRS collects this water using the same method it uses to collect humidity (Gaskill, 2023). The WPA then processes this water along with other wastewater. It first runs through the Mostly Liquid Separator, which removes gas from the liquid in the tank. The system filters the air to remove the odor before releasing it into the habitat. Then, the water runs through a particulate filter to remove the particles and then two multifiltration beds, which remove inorganic and nonvolatile organic contaminants. The system uses one bed at a time and automatically switches to the second bed when the first becomes saturated.

The system will need a new bed to replace the saturated bed. After filtration, the liquid runs through a catalytic reactor, which removes low molecular weight organics through oxidation, which occurs in the reactor where there is oxygen, elevated temperature, and a catalyst (Carter et al., 2015). The mostly cleaned water is then run through a gas separator, which removes the oxygen and gaseous oxidation by-products, which can return to the habitat. Finally, the system runs the water through an ion exchange bed to remove all dissolved oxidation byproducts, then treats it with iodine to keep it sanitized (Carter et al., 2015).

Electrical conductivity sensors examine the water’s quality and cleanliness, with the presence of contaminants increasing the water's conductivity and vice versa. Once the water meets quality standards, the system transports clean water to a storage tank for the crew to use and returns unacceptable water for reprocessing (Marshall Space Flight Center, 2004). A pump will distribute water through piping. As a whole, this system can reclaim 98% of the water it uses, which is the largest figure currently due to the BPA’s efficiency. Its use on the ISS has further proven its success. These results make this device our current best option in regard to water recycling.

There will also be an additional system, which is the Sabatier reactor. The reactor contains a catalyst that allows for carbon dioxide from the crew and hydrogen from electrolysis to react to create methane and water. The system collects this water through condensation and pumps it into the oxygen generation assembly for reuse; it then vents out the methane byproduct. This is currently the best option to preserve as much of the water used for electrolysis as possible, with a 50% preservation rate, as there is no other reaction that can easily produce a usable resource from carbon dioxide (Junaedi et al., 2011). The Sabatier reactor also serves as a backup removal system for carbon dioxide in case of failure of the carbon dioxide scrubber. Overall, these systems combined will allow for the preservation of as much water as possible and make the system as closed as possible.

**Thermal Control**

There will be two methods of thermal control: an active system and a passive system. The habitat contains multiple layers of low-emittance films less than 0.0025 mm thick, such as Mylar or Kapton, each coated with a thin metal layer on both sides and separated by a Dacron spacer (Woodard et al., 2012). This will provide insulation to minimize temperature loss. The Active Thermal Control System (ATCS) will then maintain a consistent temperature if the insulation is not enough.

The system utilizes a mechanically pumped fluid in closed-loop circuits to perform the basic heat functions of collection, transportation, and rejection to mitigate and control heat. Within the ATCS, the External Active Thermal Control System (EATCS) collects heat from external electronic equipment and Interface Heat Exchangers (IFHX) that rest on cold plates with the use of ammonia loops and transport it to radiators that are then rejected. The Early External Active Thermal Control (EEATC) performs the same role as heat transportation, with the EEATC transporting heat from the habitable volumes. The system collects heat from the IFHX, circulates the working fluid—anhydrous ammonia—using the Pump and Flow Control Subassembly (PFCS), and rejects waste heat through two orthogonally oriented stationary radiators (Boeing, 2021). The Internal Thermal Control System (ITCS) is able to maintain sufficient equipment temperature ranges by collecting, transporting, and rejecting heat. The ITCS uses a closed-loop system to provide consistent coolant to equipment and utilizes the water as the working fluid, as it is safe for the interior of the habitat module and also works efficiently as a thermal transport (Boeing, 2021). The ATCS process and its interactions with heat are visible in Figure 2.

**Figure 2**

Active Thermal Control System Architecture



![ECLSS Architecture Proposal: image1](images/eclss-architecture-proposal-image1.png)



*Note.* Process and order of heat transfer throughout system: ATCS is divided between ITCS and EEATCS, showcasing the cycle of collection, transportation, and rejection. From *Boeing*, by Boeing, 2021.

(https://www.nasa.gov/wp-content/uploads/2021/02/473486main_iss_atcs_overview.pdf).

Copyright 2021 by NASA.

A potential issue regarding cooling working fluids with the rejection of heat outside the habitat is that the exterior temperatures may be too similar to the temperature of the coolants to perform as efficiently. The temperatures of the Martian environment range between -153°C and +20°C, or -225 to 70°F, with the coldest temperatures occurring at night (NASA, 2024). Despite potential complications, compared to other thermal systems, the ATCS more easily adapts to environmental dynamics due to its ability to sense external conditions. This system, along with the passive insulation, will allow for the maintenance of temperature and will also be able to address any changes that overwhelm the natural insulation.

**Cost, Mass, and Power Budget for ECLSS**

The crew and life support systems for the habitat total five billion dollars, which is less than five percent of the maximum budget for Human Factors. Together, the air systems have a mass of 300 kg. With there being three of these systems, the total mass is 900 kg. The Active Thermal Control System has a mass of 754 kg, and the water systems have a mass of 1230 kg. There will be three water systems, leading to a total mass of 3690 kg. In total, the ECLSS for this habitat adds up to 2284 kg. The air systems each consume 4.2 kW per hour, and the thermal control system will use 0.575 kW. All of these systems will be on 24 hours a day, so the three air systems will use a total of 302.4 kWh per day, and the thermal control system will use 13.8 kWh per day. The water systems will be on for 12 hours a day and will use 0.18 kW per hour each, resulting in a consumption of 6.48 kWh per day. The total power consumption for all life support systems in the habitat will be 13.715 kW per hour and 322.68 kWh per day. In terms of budget, the systems cost five billion dollars, take up 2284 kg, and will consume 322.68 kWh per day. The primary power source for the habitat will be an ST40 Tokamak fusion reactor, which will provide more than enough power for all of the systems within the habitat. As a redundancy plan, there will be a 5.5 Kilopower nuclear reactor that is capable of powering the life support systems on its own. In the event that both of these reactors fail, there are four flywheel batteries in the habitat, which are able to power the life support systems for three days.

**Conclusion**

Developing the ECLSS will play a crucial role in sustaining the crew's health throughout the mission. The air systems, specifically the OGA and Air Revitalization System, will ensure that the crew has a continuous supply of oxygen and that they can, in both the habitats and in transit, breathe said air. The water production systems, such as the WPA, which includes the BPA, will recycle and filter 98% of water from waste products to produce drinkable water. Using closed-loop circuits, the ATCS will additionally collect, transport, and remove heat through ammonia loops that travel through the interior and exterior of the habitat. The ISS’s use of these systems has tested and proven these systems to reliably sustain the crew for the entire mission while minimizing resource loss.

**References**

> Ahmadi, M., Ghaemi, A., & Qasemnazhand, M. (2023). Lithium hydroxide as a high capacity adsorbent for CO2 capture: experimental, modeling and DFT simulation. *Scientific Reports*, *13*, 7150. https://doi.org/10.1038/s41598-023-34360-z
>
> *Air Cleaners for Removal of Odorous Compounds Associated with the Aliso Canyon Natural Gas Leak*. (n.d.). California Air Resources Board. <https://ww2.arb.ca.gov/our-work/programs/air-cleaners-ozone-products/air-cleaners-removal-odorous-compounds-associated>
>
> Boeing. (2021). *Active Thermal Control System (ATCS) Overview*. NASA; National Aeronautics and Space Administration. <https://www.nasa.gov/wp-content/uploads/2021/02/473486main_iss_atcs_overview.pdf>
>
> Carter, L., Pruit, J., Brown, C., Schaezler, R., & Bankers, L. (2015, July). *Status of ISS Water Management and Recovery \[PDF\].* <https://ntrs.nasa.gov/api/citations/20150019535/downloads/20150019535.pdf>
>
> Cmarik, G., & Knox, J. (2019). CO2 Removal Onboard the International Space Station - Material Selection and System Design. In *NASA Technical Reports Server*. National Aeronautics and Space Administration. <https://ntrs.nasa.gov/citations/20190030370>
>
> Dąbrowski, A. (2001). Adsorption-from theory to practice. *Advances in Colloid and Interface Science*, *93*, 135–224. <https://doi.org/10.1016/S0001-8686(00)00082-8>
>
> Environmental Protection Agency. (2025). *Monitoring by Control Technique - Activated Carbon Adsorber*. EPA. <https://www.epa.gov/air-emissions-monitoring-knowledge-base/monitoring-control-technique-activated-carbon-adsorber>
>
> Gaskill, M. (2023). *NASA Achieves Water Recovery Milestone on International Space Station*. NASA; National Aeronautics and Space Administration. <https://www.nasa.gov/missions/station/iss-research/nasa-achieves-water-recovery-milestone-on-international-space-station/>
>
> Ivey, B., Torralba, M., & Robinson, S. (2022). *ECLSS air revitalization technology review 2022: Review of current published units and their fault modes*. University of California Davis. <https://hdl.handle.net/2346/89720>
>
> Johnson, S., & Williams, D. (2007). *Characteristics of Post-Sorbent and High Temperature Catalytic Oxidizer Beds After Long-Term On-Orbit Use*. <https://ntrs.nasa.gov/api/citations/20070019823/downloads/20070019823.pdf>
>
> Junaedi, C., Hawley, K., Walsh, D., Roychoudhury, S., Abney, M., & Perry, J. (2011). *Compact and Lightweight Sabatier Reactor for Carbon Dioxide Reduction*. National Aeronautics and Space Administration. <https://ntrs.nasa.gov/api/citations/20120016419/downloads/20120016419.pdf>
>
> Marshall Space Flight Center. (2004). *International Space Station Environmental Control and Life Support System*. National Aeronautics and Space Administration. <https://www.nasa.gov/wp-content/uploads/2016/01/174687main_eclss_facts.pdf?emrc=0ab55e>
>
> Mohon, L. (2021). *Marshall Ships Next-Generation Air Filtration Hardware to Wallops for Flight to International Space Station*. National Aeronautics and Space Administration. <https://www.nasa.gov/missions/station/marshall-ships-next-generation-air-filtration-hardware-to-wallops-for-flight-to-international-space-station/>
>
> NASA. (2024, November 20). *Mars: Facts - NASA Science*. Science.nasa.gov; NASA. https://science.nasa.gov/mars/facts/
>
> National Aeronautics and Space Administration. (n.d.). *OCHMO-TB-004 Carbon Dioxide*. NASA. <https://www.nasa.gov/ochmo-tb-004-carbon-dioxide-2/>
>
> National Space Society. (2018). *Air Revitalization: Trace Contaminant Control Systems (TCCS)*. National Space Society. <https://nss.org/settlement/nasa/teacher/course/tccs.html>
>
> *What is a HEPA filter?* (n.d.). United States Environmental Protection Agency.
>
> Retrieved July 29, 2025, from https://www.epa.gov/indoor-air-quality-iaq/
>
> what-hepa-filter
>
> Woodard, S. E., Taylor, B. D., Jones, T. W., Shams, Q. A., Lyons, F., & Henderson, D. J. (2011). Method to Have Multilayer Thermal Insulation Provide Damage Detection. *Journal of Spacecraft and Rockets*, *48*(6), 920–930. <https://doi.org/10.2514/1.44400>
