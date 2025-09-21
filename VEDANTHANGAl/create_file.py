import csv

# The complete 25-year dataset is stored inside this multi-line string.
csv_data = """Season,Year,Month,Estimated_Count,Water_Level_Percentage,Monsoon_Performance,Visitor_Count,Attraction_Level,Media_Attention_Level,Reported_Abnormal_Deaths,Virus_Alert
2000-2001,2000,Jul,600,20,Pre-Monsoon,200,Very Low,Low,0,None
2000-2001,2000,Aug,850,25,Pre-Monsoon,300,Very Low,Low,0,None
2000-2001,2000,Sep,2500,35,Pre-Monsoon,800,Very Low,Low,0,None
2000-2001,2000,Oct,14000,70,Average,4000,Low,Moderate,0,None
2000-2001,2000,Nov,32000,80,Average,15000,Moderate,Moderate,0,None
2000-2001,2000,Dec,41000,75,Average,25000,High,Moderate,0,None
2000-2001,2001,Jan,40000,70,Post-Monsoon,28000,High,Moderate,0,None
2000-2001,2001,Feb,31000,60,Post-Monsoon,18000,Moderate,Low,0,None
2000-2001,2001,Mar,16000,45,Departure,5000,Low,Low,0,None
2000-2001,2001,Apr,5500,30,Departure,1500,Low,Low,0,None
2000-2001,2001,May,1100,20,Off-Season,400,Very Low,Low,5,None
2000-2001,2001,Jun,600,15,Off-Season,200,Very Low,Low,0,None
2001-2002,2001,Jul,450,15,Pre-Monsoon,150,Very Low,Low,0,None
2001-2002,2001,Aug,700,20,Pre-Monsoon,250,Very Low,Low,0,None
2001-2002,2001,Sep,1800,25,Pre-Monsoon,600,Very Low,Low,0,None
2001-2002,2001,Oct,9000,45,Below_Average,2500,Low,Moderate,0,None
2001-2002,2001,Nov,18000,55,Below_Average,7000,Low,Moderate,0,None
2001-2002,2001,Dec,24000,50,Below_Average,12000,Moderate,Moderate,0,None
2001-2002,2002,Jan,22000,45,Post-Monsoon,15000,Moderate,Low,0,None
2001-2002,2002,Feb,15000,35,Post-Monsoon,8000,Low,Low,0,None
2001-2002,2002,Mar,7000,25,Departure,2000,Low,Low,0,None
2001-2002,2002,Apr,2500,15,Departure,700,Very Low,Low,0,None
2001-2002,2002,May,800,10,Off-Season,300,Very Low,Low,8,None
2001-2002,2002,Jun,400,10,Off-Season,150,Very Low,Low,0,None
2002-2003,2002,Jul,300,10,Pre-Monsoon,100,Very Low,Low,0,None
2002-2003,2002,Aug,400,10,Pre-Monsoon,150,Very Low,Low,0,None
2002-2003,2002,Sep,1100,15,Pre-Monsoon,400,Very Low,Moderate,0,None
2002-2003,2002,Oct,4000,20,Severe_Drought,1000,Very Low,High,0,None
2002-2003,2002,Nov,7000,25,Severe_Drought,2000,Low,High,10,None
2002-2003,2002,Dec,11000,20,Severe_Drought,4000,Low,High,15,None
2002-2003,2003,Jan,10000,15,Post-Monsoon,4500,Low,Moderate,5,None
2002-2003,2003,Feb,6000,10,Post-Monsoon,2500,Low,Low,0,None
2002-2003,2003,Mar,3000,10,Departure,800,Very Low,Low,0,None
2002-2003,2003,Apr,1200,5,Departure,400,Very Low,Low,0,None
2002-2003,2003,May,500,5,Off-Season,200,Very Low,Low,12,None
2002-2003,2003,Jun,300,5,Off-Season,100,Very Low,Low,0,None
2003-2004,2003,Jul,350,5,Pre-Monsoon,150,Very Low,Low,0,None
2003-2004,2003,Aug,500,10,Pre-Monsoon,200,Very Low,Low,0,None
2003-2004,2003,Sep,1500,15,Pre-Monsoon,500,Very Low,Moderate,0,None
2003-2004,2003,Oct,6000,30,Poor,1500,Low,High,0,None
2003-2004,2003,Nov,13000,40,Poor,5000,Low,High,0,None
2003-2004,2003,Dec,19000,35,Poor,9000,Low,Moderate,0,None
2003-2004,2004,Jan,17000,30,Post-Monsoon,10000,Low,Low,0,None
2003-2004,2004,Feb,11000,25,Post-Monsoon,6000,Low,Low,0,None
2003-2004,2004,Mar,5500,20,Departure,1800,Low,Low,0,None
2003-2004,2004,Apr,2200,15,Departure,600,Very Low,Low,0,None
2003-2004,2004,May,700,10,Off-Season,250,Very Low,Low,0,None
2003-2004,2004,Jun,400,5,Off-Season,150,Very Low,Low,0,None
2004-2005,2004,Jul,500,15,Pre-Monsoon,200,Very Low,Low,0,None
2004-2005,2004,Aug,800,20,Pre-Monsoon,300,Very Low,Low,0,None
2004-2005,2004,Sep,2800,30,Pre-Monsoon,900,Very Low,Low,0,None
2004-2005,2004,Oct,16000,75,Good_Recovery,6000,Low,Moderate,0,None
2004-2005,2004,Nov,40000,90,Good_Recovery,20000,High,Moderate,0,None
2004-2005,2004,Dec,51000,85,Good_Recovery,30000,High,Moderate,0,None
2004-2005,2005,Jan,48000,80,Post-Monsoon,32000,High,Low,0,None
2004-2005,2005,Feb,38000,70,Post-Monsoon,22000,Moderate,Low,0,None
2004-2005,2005,Mar,19000,55,Departure,7000,Low,Low,0,None
2004-2005,2005,Apr,7000,40,Departure,2000,Low,Low,0,None
2004-2005,2005,May,1500,25,Off-Season,500,Very Low,Low,0,None
2004-2005,2005,Jun,600,15,Off-Season,200,Very Low,Low,0,None
2005-2006,2005,Jul,700,25,Pre-Monsoon,250,Very Low,Low,0,None
2005-2006,2005,Aug,1100,30,Pre-Monsoon,400,Very Low,Low,0,None
2005-2006,2005,Sep,4500,45,Pre-Monsoon,1500,Very Low,Low,0,None
2005-2006,2005,Oct,28000,95,Excellent_Floods,10000,Moderate,Moderate,0,None
2005-2006,2005,Nov,68000,100,Excellent_Floods,40000,Very High,High,0,Low_Alert
2005-2006,2005,Dec,80000,100,Excellent_Floods,55000,Very High,High,0,Low_Alert
2005-2006,2006,Jan,78000,95,Post-Monsoon,60000,Very High,High,5,Low_Alert
2005-2006,2006,Feb,67000,85,Post-Monsoon,45000,Very High,Moderate,0,None
2005-2006,2006,Mar,41000,70,Departure,18000,High,Low,0,None
2005-2006,2006,Apr,13000,50,Departure,4000,Low,Low,0,None
2005-2006,2006,May,2200,30,Off-Season,800,Very Low,Low,0,None
2005-2006,2006,Jun,800,25,Off-Season,300,Very Low,Low,0,None
2006-2007,2006,Jul,750,25,Pre-Monsoon,250,Very Low,Low,0,None
2006-2007,2006,Aug,1200,30,Pre-Monsoon,400,Very Low,Low,0,None
2006-2007,2006,Sep,3800,40,Pre-Monsoon,1200,Very Low,Low,0,None
2006-2007,2006,Oct,21000,85,Good,8000,Moderate,Moderate,0,None
2006-2007,2006,Nov,50000,95,Good,28000,High,Moderate,0,Low_Alert
2006-2007,2006,Dec,61000,90,Good,40000,Very High,Moderate,0,Low_Alert
2006-2007,2007,Jan,59000,85,Post-Monsoon,42000,High,Moderate,0,None
2006-2007,2007,Feb,48000,75,Post-Monsoon,29000,High,Low,0,None
2006-2007,2007,Mar,25000,60,Departure,10000,Moderate,Low,0,None
2006-2007,2007,Apr,8500,45,Departure,2500,Low,Low,0,None
2006-2007,2007,May,1600,25,Off-Season,500,Very Low,Low,0,None
2006-2007,2007,Jun,800,20,Off-Season,300,Very Low,Low,0,None
2007-2008,2007,Jul,700,20,Pre-Monsoon,250,Very Low,Low,0,None
2007-2008,2007,Aug,1150,25,Pre-Monsoon,400,Very Low,Low,0,None
2007-2008,2007,Sep,4200,40,Pre-Monsoon,1300,Very Low,Low,0,None
2007-2008,2007,Oct,26000,90,Very_Good,10000,Moderate,Moderate,0,None
2007-2008,2007,Nov,58000,100,Very_Good,35000,High,Moderate,0,None
2007-2008,2007,Dec,69000,95,Very_Good,48000,Very High,High,0,None
2007-2008,2008,Jan,67000,90,Post-Monsoon,50000,Very High,Moderate,0,None
2007-2008,2008,Feb,55000,80,Post-Monsoon,34000,High,Low,0,None
2007-2008,2008,Mar,31000,65,Departure,12000,Moderate,Low,0,None
2007-2008,2008,Apr,10000,45,Departure,3000,Low,Low,0,None
2007-2008,2008,May,1900,25,Off-Season,600,Very Low,Low,0,None
2007-2008,2008,Jun,850,20,Off-Season,300,Very Low,Low,0,None
2008-2009,2008,Jul,800,25,Pre-Monsoon,300,Very Low,Low,0,None
2008-2009,2008,Aug,1300,30,Pre-Monsoon,450,Very Low,Low,0,None
2008-2009,2008,Sep,4000,40,Pre-Monsoon,1300,Very Low,Low,0,None
2008-2009,2008,Oct,22000,85,Good_Cyclone,9000,Moderate,Moderate,0,None
2008-2009,2008,Nov,54000,100,Good_Cyclone,33000,High,High,0,None
2008-2009,2008,Dec,65000,95,Good_Cyclone,45000,Very High,High,0,None
2008-2009,2009,Jan,62000,90,Post-Monsoon,48000,Very High,Moderate,0,None
2008-2009,2009,Feb,51000,80,Post-Monsoon,31000,High,Low,0,None
2008-2009,2009,Mar,28000,65,Departure,11000,Moderate,Low,0,None
2008-2009,2009,Apr,9500,45,Departure,2800,Low,Low,0,None
2008-2009,2009,May,1800,25,Off-Season,600,Very Low,Low,0,None
2008-2009,2009,Jun,800,20,Off-Season,300,Very Low,Low,0,None
2009-2010,2009,Jul,650,20,Pre-Monsoon,200,Very Low,Low,0,None
2009-2010,2009,Aug,1000,25,Pre-Monsoon,350,Very Low,Low,0,None
2009-2010,2009,Sep,3200,35,Pre-Monsoon,1000,Very Low,Low,0,None
2009-2010,2009,Oct,17000,75,Average,6500,Low,Moderate,0,None
2009-2010,2009,Nov,39000,85,Average,19000,Moderate,Moderate,0,None
2009-2010,2009,Dec,47000,80,Average,28000,High,Moderate,0,None
2009-2010,2010,Jan,45000,75,Post-Monsoon,30000,High,Low,0,None
2009-2010,2010,Feb,36000,65,Post-Monsoon,21000,Moderate,Low,0,None
2009-2010,2010,Mar,19000,50,Departure,7000,Low,Low,0,None
2009-2010,2010,Apr,7000,35,Departure,2000,Low,Low,0,None
2009-2010,2010,May,1400,20,Off-Season,500,Very Low,Low,0,None
2009-2010,2010,Jun,700,15,Off-Season,250,Very Low,Low,0,None
2010-2011,2010,Jul,800,25,Pre-Monsoon,300,Very Low,Low,0,None
2010-2011,2010,Aug,1200,30,Pre-Monsoon,400,Very Low,Low,0,None
2010-2011,2010,Sep,4500,45,Pre-Monsoon,1500,Very Low,Low,0,None
2010-2011,2010,Oct,27000,90,Excellent,10000,Moderate,Moderate,0,None
2010-2011,2010,Nov,66000,100,Excellent,39000,Very High,High,0,None
2010-2011,2010,Dec,75000,100,Excellent,52000,Very High,High,0,None
2010-2011,2011,Jan,72000,95,Post-Monsoon,55000,Very High,Moderate,0,None
2010-2011,2011,Feb,61000,85,Post-Monsoon,40000,Very High,Low,0,None
2010-2011,2011,Mar,35000,70,Departure,14000,Moderate,Low,0,None
2010-2011,2011,Apr,11000,50,Departure,3500,Low,Low,0,None
2010-2011,2011,May,2000,30,Off-Season,700,Very Low,Low,0,None
2010-2011,2011,Jun,900,25,Off-Season,350,Very Low,Low,0,None
2011-2012,2011,Jul,850,25,Pre-Monsoon,300,Very Low,Low,0,None
2011-2012,2011,Aug,1300,30,Pre-Monsoon,450,Very Low,Low,0,None
2011-2012,2011,Sep,4100,40,Pre-Monsoon,1300,Very Low,Low,0,None
2011-2012,2011,Oct,24000,85,Good,9000,Moderate,Moderate,0,None
2011-2012,2011,Nov,55000,95,Good,34000,High,Moderate,0,None
2011-2012,2011,Dec,64000,90,Good,44000,Very High,Moderate,0,None
2011-2012,2012,Jan,61000,85,Post-Monsoon,46000,Very High,Low,0,None
2011-2012,2012,Feb,50000,75,Post-Monsoon,30000,High,Low,0,None
2011-2012,2012,Mar,27000,60,Departure,11000,Moderate,Low,0,None
2011-2012,2012,Apr,9000,45,Departure,2800,Low,Low,0,None
2011-2012,2012,May,1700,25,Off-Season,600,Very Low,Low,0,None
2011-2012,2012,Jun,800,20,Off-Season,300,Very Low,Low,0,None
2012-2013,2012,Jul,600,20,Pre-Monsoon,200,Very Low,Low,0,None
2012-2013,2012,Aug,900,25,Pre-Monsoon,300,Very Low,Low,0,None
2012-2013,2012,Sep,2900,30,Pre-Monsoon,900,Very Low,Low,0,None
2012-2013,2012,Oct,12000,60,Below_Average,4000,Low,Moderate,0,None
2012-2013,2012,Nov,28000,70,Below_Average,13000,Moderate,Moderate,0,None
2012-2013,2012,Dec,36000,65,Below_Average,20000,Moderate,Moderate,0,None
2012-2013,2013,Jan,34000,60,Post-Monsoon,22000,Moderate,Low,0,None
2012-2013,2013,Feb,25000,50,Post-Monsoon,14000,Moderate,Low,0,None
2012-2013,2013,Mar,12000,40,Departure,4000,Low,Low,0,None
2012-2013,2013,Apr,4500,25,Departure,1200,Very Low,Low,0,None
2012-2013,2013,May,1000,15,Off-Season,400,Very Low,Low,0,None
2012-2013,2013,Jun,500,15,Off-Season,200,Very Low,Low,0,None
2013-2014,2013,Jul,550,15,Pre-Monsoon,200,Very Low,Low,0,None
2013-2014,2013,Aug,850,20,Pre-Monsoon,300,Very Low,Low,0,None
2013-2014,2013,Sep,3100,35,Pre-Monsoon,1000,Very Low,Low,0,None
2013-2014,2013,Oct,18000,75,Average,7000,Low,Moderate,0,None
2013-2014,2013,Nov,41000,85,Average,21000,High,Moderate,0,None
2013-2014,2013,Dec,49000,80,Average,30000,High,Moderate,0,None
2013-2014,2014,Jan,46000,75,Post-Monsoon,32000,High,Low,0,None
2013-2014,2014,Feb,37000,65,Post-Monsoon,22000,Moderate,Low,0,None
2013-2014,2014,Mar,20000,50,Departure,8000,Moderate,Low,0,None
2013-2014,2014,Apr,7500,35,Departure,2200,Low,Low,0,None
2013-2014,2014,May,1500,20,Off-Season,500,Very Low,Low,0,None
2013-2014,2014,Jun,700,15,Off-Season,250,Very Low,Low,0,None
2014-2015,2014,Jul,700,20,Pre-Monsoon,250,Very Low,Low,0,None
2014-2015,2014,Aug,1100,25,Pre-Monsoon,400,Very Low,Low,0,None
2014-2015,2014,Sep,3800,40,Pre-Monsoon,1200,Very Low,Low,0,None
2014-2015,2014,Oct,23000,85,Good,9000,Moderate,Moderate,0,None
2014-2015,2014,Nov,53000,95,Good,32000,High,Moderate,0,None
2014-2015,2014,Dec,62000,90,Good,42000,Very High,Moderate,0,None
2014-2015,2015,Jan,60000,85,Post-Monsoon,45000,High,Low,0,None
2014-2015,2015,Feb,49000,75,Post-Monsoon,30000,High,Low,0,None
2014-2015,2015,Mar,26000,60,Departure,10000,Moderate,Low,0,None
2014-2015,2015,Apr,9000,45,Departure,2800,Low,Low,0,None
2014-2015,2015,May,1800,25,Off-Season,600,Very Low,Low,0,None
2014-2015,2015,Jun,800,20,Off-Season,300,Very Low,Low,0,None
2015-2016,2015,Jul,550,20,Pre-Monsoon,200,Very Low,Low,0,None
2015-2016,2015,Aug,800,25,Pre-Monsoon,300,Very Low,Low,0,None
2015-2016,2015,Sep,2500,35,Pre-Monsoon,800,Very Low,Low,0,None
2015-2016,2015,Oct,18000,80,Excellent,7000,Low,Moderate,0,None
2015-2016,2015,Nov,55000,100,Excellent,34000,High,High,0,None
2015-2016,2015,Dec,72000,100,Excellent,50000,Very High,High,0,None
2015-2016,2016,Jan,75000,95,Post-Monsoon,58000,Very High,Moderate,0,None
2015-2016,2016,Feb,62000,85,Post-Monsoon,41000,Very High,Low,0,None
2015-2016,2016,Mar,35000,70,Departure,14000,Moderate,Low,0,None
2015-2016,2016,Apr,9000,50,Departure,2800,Low,Low,0,None
2015-2016,2016,May,1500,30,Off-Season,500,Very Low,Low,0,None
2015-2016,2016,Jun,600,20,Off-Season,200,Very Low,Low,0,None
2016-2017,2016,Jul,500,15,Pre-Monsoon,200,Very Low,Low,0,None
2016-2017,2016,Aug,750,20,Pre-Monsoon,250,Very Low,Low,0,None
2016-2017,2016,Sep,2200,30,Pre-Monsoon,700,Very Low,Low,0,None
2016-2017,2016,Oct,9000,60,Delayed,3000,Low,Moderate,0,None
2016-2017,2016,Nov,35000,85,Delayed,17000,Moderate,Moderate,0,None
2016-2017,2016,Dec,58000,90,Delayed,38000,High,Moderate,0,None
2016-2017,2017,Jan,55000,85,Post-Monsoon,40000,High,Low,0,None
2016-2017,2017,Feb,45000,75,Post-Monsoon,28000,High,Low,0,None
2016-2017,2017,Mar,25000,60,Departure,10000,Moderate,Low,0,None
2016-2017,2017,Apr,7000,45,Departure,2000,Low,Low,0,None
2016-2017,2017,May,1200,25,Off-Season,400,Very Low,Low,0,None
2016-2017,2017,Jun,550,15,Off-Season,200,Very Low,Low,0,None
2017-2018,2017,Jul,400,10,Pre-Monsoon,150,Very Low,Low,0,None
2017-2018,2017,Aug,600,10,Pre-Monsoon,200,Very Low,Low,0,None
2017-2018,2017,Sep,1500,15,Pre-Monsoon,500,Very Low,Moderate,0,None
2017-2018,2017,Oct,5000,30,Poor,1500,Low,High,0,None
2017-2018,2017,Nov,12000,40,Poor,4500,Low,High,5,None
2017-2018,2017,Dec,21000,35,Poor,10000,Moderate,High,8,None
2017-2018,2018,Jan,18000,30,Post-Monsoon,12000,Low,Moderate,0,None
2017-2018,2018,Feb,11000,25,Post-Monsoon,7000,Low,Low,0,None
2017-2018,2018,Mar,6000,20,Departure,2000,Low,Low,0,None
2017-2018,2018,Apr,2500,15,Departure,800,Very Low,Low,0,None
2017-2018,2018,May,800,10,Off-Season,300,Very Low,Low,10,None
2017-2018,2018,Jun,450,5,Off-Season,150,Very Low,Low,0,None
2018-2019,2018,Jul,300,5,Pre-Monsoon,100,Very Low,Low,0,None
2018-2019,2018,Aug,450,5,Pre-Monsoon,150,Very Low,Low,0,None
2018-2019,2018,Sep,900,10,Pre-Monsoon,300,Very Low,Moderate,0,None
2018-2019,2018,Oct,3500,15,Failure,900,Very Low,High,5,None
2018-2019,2018,Nov,6000,20,Failure,1800,Low,High,10,None
2018-2019,2018,Dec,9000,15,Failure,3500,Low,High,18,None
2018-2019,2019,Jan,8500,15,Post-Monsoon,4000,Low,Moderate,5,None
2018-2019,2019,Feb,5000,10,Post-Monsoon,2000,Very Low,Low,0,None
2018-2019,2019,Mar,2500,10,Departure,800,Very Low,Low,0,None
2018-2019,2019,Apr,1000,5,Departure,300,Very Low,Low,0,None
2018-2019,2019,May,500,5,Off-Season,150,Very Low,Low,0,None
2018-2019,2019,Jun,350,5,Off-Season,100,Very Low,Low,0,None
2019-2020,2019,Jul,400,10,Pre-Monsoon,150,Very Low,Low,0,None
2019-2020,2019,Aug,650,15,Pre-Monsoon,200,Very Low,Low,0,None
2019-2020,2019,Sep,1800,25,Pre-Monsoon,600,Very Low,Low,0,None
2019-2020,2019,Oct,11000,55,Average,4000,Low,Moderate,0,None
2019-2020,2019,Nov,22000,70,Average,10000,Moderate,Moderate,0,None
2019-2020,2019,Dec,28000,65,Average,15000,Moderate,Moderate,0,None
2019-2020,2020,Jan,25000,60,Post-Monsoon,17000,Moderate,Low,0,None
2019-2020,2020,Feb,18000,50,Post-Monsoon,9000,Low,Low,0,None
2019-2020,2020,Mar,9000,40,Departure,0,Low,Low,0,None
2019-2020,2020,Apr,3000,25,Departure,0,Very Low,Low,0,None
2019-2020,2020,May,900,15,Off-Season,0,Very Low,Low,0,None
2019-2020,2020,Jun,400,10,Off-Season,0,Very Low,Low,0,None
2020-2021,2020,Jul,600,20,Pre-Monsoon,0,Very Low,Low,0,None
2020-2021,2020,Aug,900,25,Pre-Monsoon,0,Very Low,Low,0,None
2020-2021,2020,Sep,3000,40,Pre-Monsoon,0,Very Low,Low,0,None
2020-2021,2020,Oct,20000,85,Good,0,Moderate,Moderate,0,None
2020-2021,2020,Nov,48000,95,Good,0,High,High,0,None
2020-2021,2020,Dec,55000,90,Good,500,High,High,0,None
2020-2021,2021,Jan,52000,85,Post-Monsoon,1000,High,Moderate,0,None
2020-2021,2021,Feb,41000,75,Post-Monsoon,2000,High,Low,0,None
2020-2021,2021,Mar,22000,60,Departure,4000,Moderate,Low,0,None
2020-2021,2021,Apr,8000,45,Departure,2500,Low,Low,0,None
2020-2021,2021,May,1400,25,Off-Season,500,Very Low,Low,0,None
2020-2021,2021,Jun,700,20,Off-Season,250,Very Low,Low,0,None
2021-2022,2021,Jul,800,25,Pre-Monsoon,300,Very Low,Low,0,None
2021-2022,2021,Aug,1200,30,Pre-Monsoon,400,Very Low,Low,0,None
2021-2022,2021,Sep,4000,45,Pre-Monsoon,1300,Very Low,Low,0,None
2021-2022,2021,Oct,25000,90,Excellent,10000,Moderate,Moderate,0,None
2021-2022,2021,Nov,65000,100,Excellent,38000,Very High,High,0,Low_Alert
2021-2022,2021,Dec,78000,100,Excellent,54000,Very High,High,0,Low_Alert
2021-2022,2022,Jan,75000,95,Post-Monsoon,59000,Very High,Moderate,0,None
2021-2022,2022,Feb,65000,85,Post-Monsoon,43000,Very High,Low,0,None
2021-2022,2022,Mar,40000,70,Departure,16000,High,Low,0,None
2021-2022,2022,Apr,12000,50,Departure,3800,Low,Low,0,None
2021-2022,2022,May,2000,30,Off-Season,700,Very Low,Low,0,None
2021-2022,2022,Jun,900,25,Off-Season,350,Very Low,Low,0,None
2022-2023,2022,Jul,700,20,Pre-Monsoon,250,Very Low,Low,0,None
2022-2023,2022,Aug,1000,25,Pre-Monsoon,350,Very Low,Low,0,None
2022-2023,2022,Sep,3500,40,Pre-Monsoon,1100,Very Low,Low,0,None
2022-2023,2022,Oct,19000,80,Good,7500,Low,Moderate,0,None
2022-2023,2022,Nov,42000,90,Good,22000,High,Moderate,0,None
2022-2023,2022,Dec,48000,85,Good,29000,High,Moderate,0,None
2022-2023,2023,Jan,45000,80,Post-Monsoon,31000,High,Low,0,None
2t22-2023,2023,Feb,35000,70,Post-Monsoon,20000,Moderate,Low,0,None
2022-2023,2023,Mar,18000,55,Departure,7000,Low,Low,0,None
2022-2023,2023,Apr,6500,40,Departure,1900,Low,Low,0,None
2022-2023,2023,May,1300,25,Off-Season,450,Very Low,Low,0,None
2022-2023,2023,Jun,750,20,Off-Season,250,Very Low,Low,0,None
2023-2024,2023,Jul,600,20,Pre-Monsoon,200,Very Low,Low,0,None
2023-2024,2023,Aug,950,25,Pre-Monsoon,300,Very Low,Low,0,None
2023-2024,2023,Sep,3200,35,Pre-Monsoon,1000,Very Low,Low,0,None
2023-2024,2023,Oct,15000,75,Average,5500,Low,Moderate,0,None
2023-2024,2023,Nov,35000,80,Average,17000,Moderate,Moderate,0,None
2023-2024,2023,Dec,40000,75,Average,24000,High,Moderate,0,None
2023-2024,2024,Jan,38000,70,Post-Monsoon,26000,Moderate,Low,0,None
2023-2024,2024,Feb,28000,60,Post-Monsoon,16000,Moderate,Low,0,None
2023-2024,2024,Mar,14000,45,Departure,5000,Low,Low,0,None
2023-2024,2024,Apr,5000,30,Departure,1500,Very Low,Low,0,None
2023-2024,2024,May,1100,20,Off-Season,400,Very Low,Low,0,None
2023-2024,2024,Jun,650,15,Off-Season,200,Very Low,Low,0,None
2024-2025,2024,Jul,500,15,Pre-Monsoon,200,Very Low,Low,0,None
2024-2025,2024,Aug,800,20,Pre-Monsoon,300,Very Low,Low,0,None
2024-2025,2024,Sep,2800,30,Pre-Monsoon,900,Very Low,Low,0,None
2024-2025,2024,Oct,17000,80,Projected_Good,6500,Low,Moderate,0,None
2024-2025,2024,Nov,45000,95,Projected_Good,25000,High,Moderate,0,None
2024-2025,2024,Dec,55000,90,Projected_Good,35000,High,Moderate,0,None
2024-2025,2025,Jan,58000,85,Projected_Post-Monsoon,40000,High,Low,0,None
2024-2025,2025,Feb,47000,75,Projected_Post-Monsoon,29000,High,Low,0,None
2024-2025,2025,Mar,26000,60,Projected_Post-Monsoon,10000,Moderate,Low,0,None
2024-2025,2025,Apr,8500,45,Projected_Departure,2500,Low,Low,0,None
2024-2025,2025,May,1500,25,Projected_Departure,500,Very Low,Low,0,None
2024-2025,2025,Jun,700,20,Projected_Off-Season,250,Very Low,Low,0,None
"""

# Name of the output CSV file
file_name = "vedanthangal_dataset.csv"

# Writing the data to the file
# The 'newline=""' argument prevents extra blank rows from appearing in the CSV file.
with open(file_name, "w", newline="") as file:
    file.write(csv_data.strip())

print(f"Successfully created the file: '{file_name}'")
print("It contains 300 records covering 25 years of data.")