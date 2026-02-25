# Noise & Violence Testing 'Auditory Broken Windows' in NYC

# 1. Find a Question / Story

## 1.1. Project Title

Auditory Broken Windows: Exploring the Spatial Relationship Between Noise Complaints and Violent Street Crime in New York City

## 1.2. Data Story

<p align = "justify"> As a defining feature of dense cities like New York City (NYC), urban noise serves as both a public health and social-order concern. Neighborhood-level patterns of disorder that fluctuate with time, income, and land use are reflected through the city’s 311 noise complaints.[2] Positioning noise as a quantifiable indicator of social tension, recent findings demonstrate that these auditory disturbances can predict crime outcomes.[1] Suggesting plausible behavioral mechanisms, crowding, intoxication, and street-level conflict, that reinforce the “Broken Windows” notion that visible and audible disorder fosters more serious offenses, research concurrently links alcohol outlet density and nightlife environments with increased violent crime.[3][5] This project adopts an Auditory Broken Windows framework: treating nighttime noise as an “audible signal” of social disorder potentially predictive of violent street crime.
In addition, warranting geographically weighted approaches to detect local variations, recent patial research reveals that noise–environment relationships are not uniform but scale-dependent.[4]</p>

<p align = "justify"> Few studies explicitly test whether late-night noise correlates with violent street crime across NYC’s diverse neighborhoods,despite extensive 311 data. Alcohol density, and socioeconomic context shape these local relationships, as global analyses obscure how nightlife intensity.[3][5] No prior work quantifies how the strength or direction of the noise–violence relationship varies geographically, Although some documents spatial clustering and temporal rhythms in noise.[2] Underscoring this research gap is the evidence of multi-scale dependence[4]. Thus, the project questions: Are late-night noise complaints predictive of violent crime intensity in New York City, and how does this relationship vary spatially across neighborhoods?</p>

### References

* [1] Lettieri, J., Logie, K., & Paccione-Frometa, J. (2023). Noise complaints and land rezoning as a predictor of hate crimes in a New York City borough. Journal of Interpersonal Violence, 38(13–14), 8645–8667. https://doi.org/10.1177/08862605231158756

* [2] Ramphal, B., Dworkin, J. D., Pagliaccio, D., & Margolis, A. E. (2022). Noise complaint patterns in New York City from January 2010 through February 2021: Socioeconomic disparities and COVID-19 exacerbations. Environmental Research, 206, 112254. https://doi.org/10.1016/j.envres.2021.112254

* [3] Haley, S. J., Jardine, S. J., Kelvin, E. A., Herrmann, C., & Maroko, A. R. (2023). Neighborhood alcohol outlet density, historical redlining, and violent crime in New York City, 2014–2018. International Journal of Environmental Research and Public Health, 20(4), 3212. https://doi.org/10.3390/ijerph20043212

* [4] Chen, S., Yu, B., Shi, G., Cai, Y., Wang, Y., & He, P. (2025). Scale-dependent relationships between urban morphology and noise perception: A multi-scale spatiotemporal analysis in New York City. Land, 14(3), 476. https://doi.org/10.3390/land14030476

* [5] Lardier Jr., D. T., Barrios, V. R., Garcia-Reid, P., & Reid, R. J. (2021). A spatial analysis of alcohol outlet density type, abandoned properties, and police calls on aggravated assault rates in a Northeastern U.S. city. Journal of Community Health, 46(6), 1144–1153. https://doi.org/10.1080/10826084.2021.1942053

### A Resource Online Book that helped

**Crime Mapping and Spatial Data Analysis using R** by *Juanjo Medina* and *Reka Solymosi*

https://maczokni.github.io/crime_mapping/

## 1.3. Data Sources

* What is this data?
* Who created this data, and when?
* How was this data initially collected/generated?
* Which link leads to the data source?

### 1.3.1. 311 Noise Complaints

* Citywide record of non-emergency service requests; view based dataset to noise-related complaints.
* Created and maintained by NYC 311 and published on NYC Open Data; continuously updated (daily)
* Submitted by the NYC 311 system; exported to the open-data portal.
* https://data.cityofnewyork.us/Social-Services/311-Noise-Complaints/p5f6-bkga/about_data

### 1.3.2. NYPD Complaint Data (Historic)

* Incident-level records of all valid felony, misdemeanor, and violation complaints reported to NYPD (Historic covers 2006–end of last full year; pair with Current/YTD for the present year)
* Created and maintained by the New York City Police Department (NYPD); Historic is updated annually.
* This data is manually extracted every quarter and reviewed by the Office of Management Analysis and Planning.
* https://data.cityofnewyork.us/Public-Safety/NYPD-Complaint-Data-Historic/qgea-i56i/about_data

# 2. Remember your Audience

## 2.1. Who’s the audience?

* Urban policy and public safety analysts
* Urban planning students and researchers
* Community boards and local advocacy groups

## 2.2. What value will they get from the story?

* Agencies can focus enforcement, lighting, and outreach on a small set of blocks, rather than blanket policies citywide, as maps show where late-night noise most strongly predicts violent crime.
* Short lags between noise spikes and assaults inform shift schedules and patrol timing, and night–weekend seasonality.
* Visuals that help Community Boards and residents see the why behind proposed changes.
* Predictive flagging nights/places that deserve proactive outreach before incidents escalate, supported by coupled noise/assault dynamics.

# 3. Find and Stage Your Data

## 3.1. Libraries Import

### 3.1.1. Core Data Handling

### 3.1.2. Geospatial & Spatial Operations

### 3.1.3. Data Visualization

### 3.1.4. System & Utilities

## 3.2. Common setup

### 3.2.1. Data Navigation

### 3.2.2. Study Window

## 3.3. Read Datasets

### 3.3.1. 311 Noise Complaints

### 3.3.2. NYPD Complaint Data (Historic)

## 3.4. Clean, Standardize, and Convert Data

### 3.4.1. 311 Noise Complaints

#### a) Check Missing Values

The NaN values are not errors, but are actually logical.
A noise complaint about a loud party in an apartment building should not have data in columns like Taxi Pick Up Location or Bridge Highway Name. Those fields are perhaps applicable to other types of 311 complaints.

#### b) Select and Rename Columns

#### c) Convert to Datetime and Extract Features

#### d) Drop Rows with Missing Essential Data

#### e) Filter by Date and Time

### 3.4.2. NYPD Complaint Data (Historic)

#### a) Check Missing Values

#### b) Select and Rename Columns

#### c) Convert to Datetime

#### d) Drop Rows with Missing Essential Data

#### e) Filter by Date and Crime Type

### 3.4.3. Create Aggregation Grid and Export

I'm aggregating noise and crime into a common spatial unit, so that I can compare them. I will create a grid that covers NYC, count the number of points from each dataset that fall into each grid cell, and save the result.

#### a) Convert to GeoDataFrames

#### b) Analysis Grid

Let's calculate the total area covered by the data and lay a grid of 500x500 foot squares over it.

#### c) Aggregate Data onto the Grid and Export

# 4. Explore and Vet your Data Sources

Before I try to conduct formal statistical tests in Step 5, I want to check and understand the characteristics of the variables: their distributions, their relationship with each other, and their spatial patterns.

## 4.1. Inspect Data

All datasets share the same CRS (EPSG 2263), expected record sizes, and core columns are intact.

## 4.2. Attribute Distributions

I'll examine the statistical distributions of the noise and crime counts within the 500x500 foot grid cells. This is important for understanding the nature of the data; highly skewed data suggests that events are concentrated in a few areas, justifying the use of local spatial statistics later on.

The distributions of noise and crime counts per grid cell are highly skewed, most of cells have zero or very few events. A small number of cells have high counts, which is indicating significant spatial clustering and the presence of hot spots for both noise complaints and violent street crime.

## 4.3. Temporal Distribution

##4.4. Spatial Coverage and Hotspots

Map both point datasets to visually inspect coverage and clustering patterns.

## 4.4. Hourly & Daily Patterns

Check if both phenomena exhibit similar nocturnal peaks.

## 4.5. Correlation on Aggregated Grid

## 4.6. Spatial Autocorrelation

There is a positive Spatial Autocorrelation. The points in both scatterplots tend to cluster along a positive slope (from bottom-left to top-right).

This means that grid cells with high noise counts are more likely to be located near other cells with high noise counts (noise hot spots), and cells with high crime counts are more likely to be near other cells with high crime counts (crime hot spots).

Similarly, cells with low counts are likely near other cells with low counts (spatial cold spots).
The fact that most points fall into the HH and LL quadrants suggests that noise and crime are not randomly distributed in space; they tend to cluster together.

The calculated Moran's I values would provide a statistical measure of the strength of this spatial clustering.

In simple terms, both noise complaints and violent street crime show a tendency to occur in concentrated geographic areas.

# 5. Filter Results and Build and Validate Models

## 5.1. Identifying Local Clusters (LISA)

I'm choosing LISA because it goes beyond simply stating spatial clustering exists,  it allows for the identification and visualization of where that clustering occurs, which helps see the spatial relationship between noise and violent street crime at a localized level.

The LISA cluster maps for noise complaints and violent crime show up some neighbourhoods where noise complaints and violent crime are both way more common than elsewhere (High-High, or HH), and others where they're really rarer than anywhere else (Low-Low, or LL). They also show areas where high noise complaint counts are surrounded by low crime counts (High-Low, or HL) and neighbourhoods with low noise complaint counts but high crime counts (Low-High, or LH).

* High-High (HH) Clusters (Hot Spots) : These are the areas where there's a clear statistical case for a concentration of high noise complaint counts or high violent crime counts. On the map, the "hot spots" for each of these issues are pretty easy to spot, and what's striking is that they're not just random scattered across the map. I can see pretty clearly defined geographic areas where high values are really clustering together for both noise and crime.

* Low-Low (LL) Clusters (Cold Spots) : These neighbourhoods are where we find a clear statistical concentration of low noise complaint counts or low violent crime counts, the "cold spots". These are the areas where the issues are really less of a problem.

* High-Low (HL) and Low-High (LH) Clusters : These areas are where the numbers are really out of line with their neighbours. For example, we might see a neighbourhood with a high number of noise complaints right in the middle of a area with really low noise complaints. That could suggest a specific trouble spot or some unique aspect of that neighbourhood.

By looking at these two maps side by side I can get a pretty good sense of the extent to which the noise hot spots overlap with the crime hot spots. Where the overlaps are greatest we're probably looking at places that are worth taking a closer look at to see if the "Auditory Broken Windows" hypothesis holds any water.

## 5.2. Local Spatial Model (GWR)

I will now use Geographically Weighted Regression (GWR), to see the relationship between noise and crime to vary across space.

At first I will determine the optimal bandwidth, which controls the geographic scope of each local regression. I will use an adaptive bandwidth, which defines the scope by a number of nearest neighbors rather than a fixed distance.

I believe it's appropriate for our data because the density of grid cells with events varies across NYC.

### 5.2.1. Bandwith Selection

The optimal bandwidth value of 57.0 in the Geographically Weighted Regression (GWR) model represents the number of nearest neighbors (including the focal location) used in each local regression.

The value 57.0 means each grid cell’s regression uses data from its 56 nearest neighbors plus itself.
This bandwidth controls how smooth or localized the coefficients are, smaller bandwidths yield more localized results, while larger ones produce smoother patterns.

A bandwidth of 57 indicates that the spatial relationship between noise complaints and violent crime operates at a local neighborhood scale in NYC.

I will use this optimal bandwidth (57) to run the GWR model and generate local coefficients and diagnostics.

### b) GWR Model Fitting

The GWR summary output shows that accounting for spatial variation greatly improves model performance compared to a global model.

R2 = 0.012 shows that noise complaints explain very little of violent crime when spatial variation is ignored.

For adjusted R2 = 0.502, allowing the relationship to vary geographically explains much more variation.

The GWR model captures significant spatial differences in how noise relates to violent crime, providing a much better fit (Adj. R2 = 0.502) than the global model.

### c) Visualizing GWR Results

The GWR result maps offer a fascinating glimpse into how the relationship between noise complaints and violent crime plays out all over NYC.

* The Local R2 Map shows you where the GWR model is actually doing a pretty decent job of predicting things. Where you see high R2 values it means noise complaints are almost always a good indicator of violent crime in those areas, but where the numbers are low you might see that theres a lot more going on there.

* On the Local Coefficient Map the colour scheme gives a quick sense of whether higher noise levels are being linked to more crime (which would be a warm colour) or less crime (which is a cool one).

* The Significant Coefficient Map only shows the places where the relationship has been proven to be statistically significant, so those are the areas where you know that noise is a reliable predictor of crime, and in other areas we might not see as much evidence of a link.

What these maps show is that while noise complaints are definitely a factor in some parts of NYC, its not the whole story, and they give us some valuable insight into where efforts should be focused when it comes to crime prevention & policy.

# 6. Effective use of Visualizations (EDA and vetting) and development of Key Visualizations of Final Results

My initial data vetting involved creating histograms for both noise and crime counts within the grid cells, in Section 4.2. With most cells having zero events and a few containing hotspots of activity, these visuals were crucial as they immediately revealed highly skewed distributions. It has shown that a single city-wide analysis statistically justified my decision to use local spatial statistics like LISA and GWR to explore these geographic variations.

I created a line chart in Section 4.3 that plots late-night noise complaints against violent street crimes on a monthly basis, to explore the temporal aspect of my data. Peaking during the summer months, this visualization clearly shows that both phenomena share a seasonal pattern. "Social activities driving both noise and crime are linked, adding another dimension to the story beyond just spatial proximity", this temporal correlation supports my underlying hypothesis.

Found in Section 5.1, is the side-by-side presentation of the LISA cluster maps, a key part of my final analysis. These maps statistically identify the significant hot spots (High-High clusters) and cold spots (Low-Low clusters) for both noise complaints and violent crime. I can directly show the audience the specific neighborhoods where high levels of noise and high levels of crime geographically overlap, by visually comparing these maps, providing the primary evidence to support my "Auditory Broken Windows" narrative.

The Geographically Weighted Regression (GWR) maps in Section 5.2.1.c, are the most critical visualizations for communicating my final results. While the Local Coefficient map reveals how the nature of this relationship changes across different neighborhoods, The Local R2 map identifies where the noise-crime model is most effective. The map of Statistically Significant Coefficients isolates the precise, most importantly, verifiable areas where late-night noise is a reliable predictor of violent crime.

# 7. Interpretation

### Exploratory Phase

In order to see its basci patterns, I started by exploring my data. The KDE map, an initial visualization, showed me that both noise and crime were clustered in specific "hotspots" rather than being spread out evenly. It was very weak, when I tested the city-wide correlation. Thus I believed that a single global analysis wouldn't work; I needed to use spatial statistics to understand the relationship at a neighborhood level.

### Proving the Need for a Local Model

I first used LISA maps to statistically confirm and pinpoint the exact locations of the noise and crime hotspots, to build a strong case for a local analysis. I deliberately built a simple city-wide (OLS) regression model to show its flaws afterwards. The model performed poorly and, most importantly, the map of its residuals showed clear geographic patterns. This proved that a global model was missing key spatial information and provided a solid statistical justification for moving to a more advanced, geographically-focused method.

### Final Interpretation with GWR

Allowing me to examine the noise-crime relationship in every neighborhood, my main analysis used Geographically Weighted Regression (GWR). My Local R2 map showed that my "Auditory Broken Windows" theory explains a lot about crime in some areas but very little in others. The Significant Coefficients map, directly answered my research question by showing exactly where the link between late-night noise and violent crime is a statistically significant reality, and was my final and most important visualization.


My conclusion is that the theory holds true, but only in specific, identifiable neighborhoods across New York City.

# 8. Communicate the Story to your intended audience using your visualizations, interpretations, and project step narratives

### Role of the DSA-Project Life Cycle

My project directly followed the DSA-Project Life Cycle. I started by defining my research question and acquiring the data (Steps 1 & 2). By filtering records and engineering a spatial grid (Step 3), I performed extensive data cleaning and shaping. Guiding my modeling choices (Step 4), my exploratory analysis revealed spatial clustering. Then, I built my final GWR model. This entire process allowed me to develop a coherent data story with clear visual evidence (Step 7).

### The Project Story and the "So What!"

I wanted to see if late-night noise, a sign of disorder, was a reliable predictor of violent street crime. My project tells the story of the "Auditory Broken Windows" theory in New York City.

The "So What!" is that the relationship is not a city-wide rule, but specific geographically phenomenon. My final GWR map clearly shows significant and strong statistical link in neighborhoods. This provides a data-driven guide for policymakers, suggesting that resources aimed at curbing disorder to prevent crime should be targeted specifically to these hotspot areas.

### Why I Chose This Topic and What Makes It Unique

I chose this topic because I wanted to test out a part of our use case study project, however it ended up being a whole lot more than I expected, thus I downscaled the project. What makes the project unique is its specific "Auditory Broken Windows" framework combined with the use of local spatial statistics to demonstrate where the theory holds true.

### Why It's a Data Science Project

It follows a structured process of forming a hypothesis, used statistical models to extract an actionable, got non-obvious insight from large datasets, engineered a key feature (the spatial grid), that's why it's a data science project.

### What I Would Change

I would incorporate additional socio-economic and environmental data, If I did it over again; that's what I started from bbut ended up deleting the other datasets I had incorporated. I would add variables like population density, the number of alcohol-serving businesses, and income levels could help explain why the relationship between noise and crime is so strong in certain neighborhoods and not in others, adding another layer of depth to the story.
