CREATE DATABASE Chennai_Diwali_Analysis;

USE Chennai_Diwali_Analysis;


USE Chennai_Diwali_Analysis;

CREATE TABLE Air_Quality (
    ID INT AUTO_INCREMENT PRIMARY KEY,
    Date DATE,
    Location VARCHAR(100),
    SO2 DECIMAL(10,2),
    NO2 DECIMAL(10,2),
    PM10 DECIMAL(10,2),
    PM2_5 DECIMAL(10,2),
    AQI INT,
    Remark VARCHAR(50)
);

SELECT COUNT(*) AS Total_Records
FROM Air_Quality;

SELECT DISTINCT Location
FROM Air_Quality;

SELECT *
FROM Air_Quality
LIMIT 10;


1. Average AQI by location
SELECT Location, ROUND(AVG(AQI),2) AS Avg_AQI
FROM Air_Quality
GROUP BY Location
ORDER BY Avg_AQI DESC;

2. Highest AQI
SELECT Location, MAX(AQI) AS Highest_AQI
FROM Air_Quality
GROUP BY Location
ORDER BY Highest_AQI DESC;

3. Average pollutants
SELECT
 ROUND(AVG(PM2_5),2) AS Avg_PM25,
 ROUND(AVG(PM10),2) AS Avg_PM10,
 ROUND(AVG(SO2),2) AS Avg_SO2,
 ROUND(AVG(NO2),2) AS Avg_NO2
FROM Air_Quality;

4. Daily AQI trend
SELECT Date, ROUND(AVG(AQI),2) AS Daily_Avg_AQI
FROM Air_Quality
GROUP BY Date
ORDER BY Date;

5. Rank locations by average AQI
SELECT
 Location,
 ROUND(AVG(AQI),2) AS Avg_AQI,
 RANK() OVER (ORDER BY AVG(AQI) DESC) AS AQI_Rank
FROM Air_Quality
GROUP BY Location;

