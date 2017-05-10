%read data from files
avgDeg = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\avg_deg_data.txt','%f');
avgClustering = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\avg_clustering_data.txt','%f');
ccAvgNodes = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\cc_avg_nodes_data.txt','%f');
ccAvgShortestPath = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\cc_avg_shortest_path_data.txt','%f');
ccMaxSize = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\cc_max_size_data.txt','%f');
ccNum = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\cc_num_data.txt','%f');
lapMaxEigVal = textread('C:\Users\dorbo\Desktop\בר אילן\שנה ג\סדנא לפרויקטים\קוד\NetworkProject\python\data\lap_eig_val_max_data.txt','%f');

% plot
plot(log(ccMaxSize), log(ccAvgNodes),'*');