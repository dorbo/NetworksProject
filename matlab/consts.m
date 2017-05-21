%read data from files
avgDeg = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2004\avg_deg_data.txt','%f');
avgClustering = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2004\avg_clustering_data.txt','%f');
ccAvgNodes = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2004\cc_avg_nodes_data.txt','%f');
ccAvgShortestPath = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2004\cc_avg_shortest_path_data.txt','%f');
ccMaxSize = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2004\cc_max_size_data.txt','%f');
ccNum = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2004\cc_num_data.txt','%f');
lapMaxEigVal = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2004\lap_eig_val_max_data.txt','%f');

c = zeros(3, 1);
m = zeros(3, 1);
% c1
% plot 1 log(lapMaxEigVal(log(avgDeg)))
subplot(3,1,1)
plot(log(avgDeg), log(lapMaxEigVal), '*');
hold on;

% regression
reg = linearLogReg(avgDeg, lapMaxEigVal, max(size(avgDeg)));
n =  reg(1);
m(1) =  reg(2);
x = -10:0.01:10;
y = m(1)*x + n;
plot(x,y);
c(1) = exp(n);

%c2
% plot 2 log(ccAvgShortestPath(log(avgClustering)))
subplot(3,1,2)
plot(log(avgClustering), log(ccAvgShortestPath), '*');
hold on;

% regression
reg = linearLogReg(avgClustering, ccAvgShortestPath, max(size(avgClustering)));
n =  reg(1);
m(2) =  reg(2);
x = -10:0.01:10;
y = m(2)*x + n;
plot(x,y);
c(2) = exp(n);

%c3
% plot 3 log(ccMaxSize(log(ccAvgNodes)))
subplot(3,1,3)
plot(log(ccAvgNodes(1:80)), log(ccMaxSize(1:80)),'*');
hold on;

% regression
reg = linearLogReg(ccAvgNodes, ccMaxSize, 80);

n =  reg(1);
m(3) =  reg(2);
x = -10:0.01:10;
y = m(3)*x + n;
plot(x,y);
c(3) = exp(n);
