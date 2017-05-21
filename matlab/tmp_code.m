clear

% load data
% sp2004
avg_deg_data_2004 = textread('data\sp2004\avg_deg_data.txt','%f');
avg_clustering_data_2004 = textread('data\sp2004\avg_clustering_data.txt','%f');
cc_avg_nodes_data_2004 = textread('data\sp2004\cc_avg_nodes_data.txt','%f');
cc_avg_shortest_path_data_2004 = textread('data\sp2004\cc_avg_shortest_path_data.txt','%f');
cc_max_size_data_2004 = textread('data\sp2004\cc_max_size_data.txt','%f');
cc_num_data_2004 = textread('data\sp2004\cc_num_data.txt','%f');
lap_eig_val_max_2004 = textread('data\sp2004\cc_num_data.txt','%f');

% sp2006
avg_deg_data_2006 = textread('data\sp2006\avg_deg_data.txt','%f');
avg_clustering_data_2006 = textread('data\sp2006\avg_clustering_data.txt','%f');
cc_avg_nodes_data_2006 = textread('data\sp2006\cc_avg_nodes_data.txt','%f');
cc_avg_shortest_path_data_2006 = textread('data\sp2006\cc_avg_shortest_path_data.txt','%f');
cc_max_size_data_2006 = textread('data\sp2006\cc_max_size_data.txt','%f');
cc_num_data_2006 = textread('data\sp2006\cc_num_data.txt','%f');
lap_eig_val_max_2006 = textread('data\sp2006\lap_eig_val_max_data.txt','%f');

% a1=dir('data/*2004.txt');
% for i=1:numel(a1)
%     load(a1(i).name)
% end
% a1=dir('data/*2006.txt');
% for i=1:numel(a1)
%     load(a1(i).name)
% end

% data in matrixs x4 - sp2004, x6 - sp2006
% each column in x is different feature data 
x4 = [avg_deg_data_2004'; cc_avg_shortest_path_data_2004'; cc_num_data_2004'; cc_max_size_data_2004'; avg_clustering_data_2004'; cc_avg_nodes_data_2004'; lap_eig_val_max_2004'];
x6 = [avg_deg_data_2006'; cc_avg_shortest_path_data_2006'; cc_num_data_2006'; cc_max_size_data_2006'; avg_clustering_data_2006'; cc_avg_nodes_data_2006'; lap_eig_val_max_2006'];

% plot feature j as a function of feature j in loglog scale
figure('Name','Features')
for i = 1:7
    for j = 1:7
        subplot(7,7,(i-1)*7+j)
        loglog(x4(i,:), x4(j,:), '*')
        hold on
        loglog(x6(i,:), x6(j,:), 'r*')

        % Good - index where log wouldn't be -inf
        Good4 = find(x4(i,:) > 0 & x4(j,:) > 0);
        beta4(i,j,:) = regress(log10(x4(j,Good4))',[log10(x4(i,Good4)); ones(numel(Good4),1)']');

        Good6 = find(x6(i,:) > 0 & x6(j,:) > 0);
        beta6(i,j,:) = regress(log10(x6(j,Good6))',[log10(x6(i,Good6)); ones(numel(Good6),1)']');
    end
end

% z(i,j,:) - the constant in the linear regression of feature j as a
% function of feature i (in loglog)

for i = 1:7
    for j = 1:7
        Good4 = find(x4(i,:) > 0 & x4(j,:) > 0);
        z4(i,j,:) = log10(x4(j,:)) - beta4(i,j,1) * log10(x4(i,:));
        
        Good6 = find(x6(i,:) > 0 & x6(j,:) > 0);
        z6(i,j,:) = log10(x6(j,:)) - beta6(i,j,1) * log10(x6(i,:));
    end
end

% figure('Name','consts')
% for i = 1:7
%     for j = 1:7
%         subplot(7,7,(i-1)*7+j)
%         plot(z4(i,:),z4(j,:),'*')
%         hold on
%         plot(z6(i,:),z6(j,:),'r*')
%     end
% end

Good4 = ones(size(z4(1,1,:)));
Good6 = ones(size(z6(1,1,:)));

%ignoring inf and nan results
for i = 1:7
    for j = 1:7
        Good4 = Good4 & (~isinf(z4(i,j,:))) & (~isnan(z4(i,j,:)));
        Good6 = Good6 & (~isinf(z6(i,j,:))) & (~isnan(z6(i,j,:)));
    end
end
Good4 = reshape(Good4,[1 numel(Good4)]);
Good6 = reshape(Good6,[1 numel(Good6)]);

% for i = 1:7
%     for j = 1:7
%         p4((i-1)*7+j,:) = z4(i,j,find(Good4));
%         p6((i-1)*7+j,:) = z6(i,j,find(Good6));
%     end
% end

% index - the pairs of features we use in pca
index = [ 1 7; 2 7; 3 7; 4 7; 5 7; 6 7];
for k = 1:max(size(index))
    i = index(k,1);
    j = index(k,2);
    
    % p - 2d matrix of consts from relevant z info (acording to index)
    p4(k,:) = z4(i,j,find(Good4));
    p6(k,:) = z6(i,j,find(Good6));
end

% pca on p
[coeff4, score4, LATENT4, TSQUARED4, EXPLAINED4, MU4] = pca(p4');
[coeff6, score6, LATENT6, TSQUARED6, EXPLAINED6, MU6] = pca(p6');
 
% plot in 2d of pca on p
figure(5)
plot(score4(:,1),score4(:,2),'*')
hold on
plot(score6(:,1),score6(:,2),'r*')
