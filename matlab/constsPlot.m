% sp2004
%read data from files
avgDeg = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2004\avg_deg_data.txt','%f');
avgClustering = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2004\avg_clustering_data.txt','%f');
ccAvgNodes = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2004\cc_avg_nodes_data.txt','%f');
ccAvgShortestPath = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2004\cc_avg_shortest_path_data.txt','%f');
ccMaxSize = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2004\cc_max_size_data.txt','%f');
ccNum = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2004\cc_num_data.txt','%f');
lapMaxEigVal = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2004\lap_eig_val_max_data.txt','%f');


%for each snapshot, canculate c vector

%avgDeg and lapMaxEigVal
% regression
reg = linearLogReg(avgDeg, lapMaxEigVal, max(size(avgDeg)));
n(1) =  reg(1);
m(1) =  reg(2);

reg = linearLogReg(avgClustering, ccAvgShortestPath, max(size(avgClustering)));
n(2) =  reg(1);
m(2) =  reg(2);

reg = linearLogReg(ccAvgNodes, ccMaxSize, max(size(ccAvgNodes)));
n(3) =  reg(1);
m(3) =  reg(2);

const = zeros(300, 3);
k = 1;
for t = 1:300
    if ~(avgDeg(t) == 0 || avgClustering(t) == 0 || ccAvgNodes(t) == 0)
        %c1
        c1 =lapMaxEigVal(t)/(avgDeg(t)^m(1));
        %c2
        c2 = ccAvgShortestPath(t)/(avgClustering(t)^m(2));
        %c3
        c3 =ccMaxSize(t)/(ccAvgNodes(t)^m(3));
        if (((~isnan(c1))&& c1 ~= Inf) && ((~isnan(c2)) && c2 ~= Inf) && ((~isnan(c3)) && c3 ~= Inf))
            const(k, 1:3) = [c1 c2 c3];
            k = k + 1;
        end
    end
%notice: size of const is unknown!!(smaller than 300)
end

pcaM=pca(const(1:(k-1), :));

TwoD = pcaM(1:2,:)*(const(1:(k-1), :)');

plot(TwoD(1,:), TwoD(2,:), '*');
hold on;

% sp2006

%read data from files
avgDeg = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2006\avg_deg_data.txt','%f');
avgClustering = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2006\avg_clustering_data.txt','%f');
ccAvgNodes = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2006\cc_avg_nodes_data.txt','%f');
ccAvgShortestPath = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2006\cc_avg_shortest_path_data.txt','%f');
ccMaxSize = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2006\cc_max_size_data.txt','%f');
ccNum = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2006\cc_num_data.txt','%f');
lapMaxEigVal = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\sp2006\lap_eig_val_max_data.txt','%f');


%for each snapshot, canculate c vector

%avgDeg and lapMaxEigVal
% regression
reg = linearLogReg(avgDeg, lapMaxEigVal, max(size(avgDeg)));
n(1) =  reg(1);
m(1) =  reg(2);

reg = linearLogReg(avgClustering, ccAvgShortestPath, max(size(avgClustering)));
n(2) =  reg(1);
m(2) =  reg(2);

reg = linearLogReg(ccAvgNodes, ccMaxSize, max(size(ccAvgNodes)));
n(3) =  reg(1);
m(3) =  reg(2);

const = zeros(300, 3);
k = 1;
for t = 1:300
    if ~(avgDeg(t) == 0 || avgClustering(t) == 0 || ccAvgNodes(t) == 0)
        %c1
        c1 =lapMaxEigVal(t)/(avgDeg(t)^m(1));
        %c2
        c2 = ccAvgShortestPath(t)/(avgClustering(t)^m(2));
        %c3
        c3 =ccMaxSize(t)/(ccAvgNodes(t)^m(3));
        if (((~isnan(c1))&& c1 ~= Inf) && ((~isnan(c2)) && c2 ~= Inf) && ((~isnan(c3)) && c3 ~= Inf))
            const(k, 1:3) = [c1 c2 c3];
            k = k + 1;
        end
    end
%notice: size of const is unknown!!(smaller than 300)
end

pcaM=pca(const(1:(k-1), :));

TwoD = pcaM(1:2,:)*(const(1:(k-1), :)');

plot(TwoD(1,:), TwoD(2,:), '*');

hold off;