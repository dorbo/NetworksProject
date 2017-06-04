clear

% load data
% sp2004
avg_clustering_data_2004 = textread('data\sp2004\avg_clustering_data_2004.txt','%f');
avg_deg_data_2004 = textread('data\sp2004\avg_deg_data_2004.txt','%f');
betweenness_data_2004 = textread('data\sp2004\betweenness_data_2004.txt','%f');
betweenness_normalized_data_2004 = textread('data\sp2004\betweenness_normalized_data_2004.txt','%f');
cc_avg_nodes_data_2004 = textread('data\sp2004\cc_avg_nodes_data_2004.txt','%f');
cc_avg_shortest_path_data_2004 = textread('data\sp2004\cc_avg_shortest_path_data_2004.txt','%f');
cc_max_size_data_2004 = textread('data\sp2004\cc_max_size_data_2004.txt','%f');
cc_num_data_2004 = textread('data\sp2004\cc_num_data_2004.txt','%f');
deg_centrality_data_2004 = textread('data\sp2004\deg_centrality_data_2004.txt','%f');
density_data_2004 = textread('data\sp2004\density_data_2004.txt','%f');
diameter_data_2004 = textread('data\sp2004\diameter_data_2004.txt','%f');
edge_betweenness_data_2004 = textread('data\sp2004\edge_betweenness_data_2004.txt','%f');
eig_val_max_data_2004 = textread('data\sp2004\eig_val_max_data_2004.txt','%f');
% eig_val_min_data_2004 = textead('data\sp2004\eig_val_min_data_2004.txt','%f');
lap_eig_val_max_data_2004 = textread('data\sp2004\lap_eig_val_max_data_2004.txt','%f');
% lap_eig_val_min_data_2004 = textread('data\sp2004\lap_eig_val_min_data_2004.txt','%f');
motifs3_data_2004 = textread('data\sp2004\motifs3_data_2004.txt','%f');
smallworld_data_2004 = textread('data\sp2004\smallworld_data_2004.txt','%f');
transitivity_data_2004 = textread('data\sp2004\transitivity_data_2004.txt','%f');

x4 = [avg_clustering_data_2004'; avg_deg_data_2004'; betweenness_data_2004'; betweenness_normalized_data_2004'; cc_avg_nodes_data_2004'; cc_avg_shortest_path_data_2004'; cc_max_size_data_2004'; cc_num_data_2004'; deg_centrality_data_2004'; density_data_2004'; diameter_data_2004'; edge_betweenness_data_2004'; eig_val_max_data_2004'; lap_eig_val_max_data_2004'; motifs3_data_2004'; smallworld_data_2004'; transitivity_data_2004'];

% sp2006
avg_clustering_data_2006 = textread('data\sp2006\avg_clustering_data_2006.txt','%f');
avg_deg_data_2006 = textread('data\sp2006\avg_deg_data_2006.txt','%f');
betweenness_data_2006 = textread('data\sp2006\betweenness_data_2006.txt','%f');
betweenness_normalized_data_2006 = textread('data\sp2006\betweenness_normalized_data_2006.txt','%f');
cc_avg_nodes_data_2006 = textread('data\sp2006\cc_avg_nodes_data_2006.txt','%f');
cc_avg_shortest_path_data_2006 = textread('data\sp2006\cc_avg_shortest_path_data_2006.txt','%f');
cc_max_size_data_2006 = textread('data\sp2006\cc_max_size_data_2006.txt','%f');
cc_num_data_2006 = textread('data\sp2006\cc_num_data_2006.txt','%f');
deg_centrality_data_2006 = textread('data\sp2006\deg_centrality_data_2006.txt','%f');
density_data_2006 = textread('data\sp2006\density_data_2006.txt','%f');
diameter_data_2006 = textread('data\sp2006\diameter_data_2006.txt','%f');
edge_betweenness_data_2006 = textread('data\sp2006\edge_betweenness_data_2006.txt','%f');
eig_val_max_data_2006 = textread('data\sp2006\eig_val_max_data_2006.txt','%f');
% eig_val_min_data_2006 = textead('data\sp2006\eig_val_min_data_2006.txt','%f');
lap_eig_val_max_data_2006 = textread('data\sp2006\lap_eig_val_max_data_2006.txt','%f');
% lap_eig_val_min_data_2006 = textread('data\sp2006\lap_eig_val_min_data_2006.txt','%f');
motifs3_data_2006 = textread('data\sp2006\motifs3_data_2006.txt','%f');
smallworld_data_2006 = textread('data\sp2006\smallworld_data_2006.txt','%f');
transitivity_data_2006 = textread('data\sp2006\transitivity_data_2006.txt','%f');

x6 = [avg_clustering_data_2006'; avg_deg_data_2006'; betweenness_data_2006'; betweenness_normalized_data_2006'; cc_avg_nodes_data_2006'; cc_avg_shortest_path_data_2006'; cc_max_size_data_2006'; cc_num_data_2006'; deg_centrality_data_2006'; density_data_2006'; diameter_data_2006'; edge_betweenness_data_2006'; eig_val_max_data_2006'; lap_eig_val_max_data_2006'; motifs3_data_2006'; smallworld_data_2006'; transitivity_data_2006'];

% data in matrixs x4 - sp2004, x6 - sp2006
% each column in x is different feature data 
% x4 = [avg_deg_data_2004'; cc_avg_shortest_path_data_2004'; cc_num_data_2004'; cc_max_size_data_2004'; avg_clustering_data_2004'; cc_avg_nodes_data_2004'; lap_eig_val_max_2004'];
% x6 = [avg_deg_data_2006'; cc_avg_shortest_path_data_2006'; cc_num_data_2006'; cc_max_size_data_2006'; avg_clustering_data_2006'; cc_avg_nodes_data_2006'; lap_eig_val_max_2006'];

% plot feature j as a function of feature i in loglog scale
s = min(size(x4));
figure('Name','Features')
for i = 1:min(size(x4))
    for j = 1:min(size(x4))
        subplot(s,s,(i-1)*s+j)
        loglog(x4(i,:), x4(j,:), 'b*')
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
for i = 1:min(size(x4))
    for j = 1:min(size(x4))
        z4(i,j,:) = log10(x4(j,:)) - beta4(i,j,1) * log10(x4(i,:));
        z6(i,j,:) = log10(x6(j,:)) - beta6(i,j,1) * log10(x6(i,:));
    end
end

Good4 = ones(size(z4(1,1,:)));
Good6 = ones(size(z6(1,1,:)));

%ignoring inf and nan results
for i = 1:min(size(x4))
    for j = 1:min(size(x4))
        Good4 = Good4 & (~isinf(z4(i,j,:))) & (~isnan(z4(i,j,:)));
        Good6 = Good6 & (~isinf(z6(i,j,:))) & (~isnan(z6(i,j,:)));
    end
end
Good4 = reshape(Good4,[1 numel(Good4)]);
Good6 = reshape(Good6,[1 numel(Good6)]);

% plot consts of regression of feature j as a function of feature i
% in loglog scale
figure('Name','Consts')
for i = 1:min(size(x4))
    for j = 1:min(size(x4))
        subplot(s,s,(i-1)*s+j)
        plot(reshape(z4(i,j,find(Good4)), [1 numel(find(Good4))]), 0, 'b*')
        hold on
        plot(reshape(z6(i,j,find(Good6)), [1 numel(find(Good6))]), 0, 'r*')
    end
end

% index - the pairs of features we use in pca
index = [ 8 10; 8 11; 8 12; 8 13; 8 15; 8 16];
for k = 1:max(size(index))
    i = index(k,1);
    j = index(k,2);

% k = 1;
% for i = 1:min(size(x4))
%     for j = 1:min(size(x4))
    % p - 2d matrix of consts from relevant z info (acording to index)
    p4(k,:) = z4(i,j,find(Good4));
    p6(k,:) = z6(i,j,find(Good6));
%    k = k + 1;
%    end
end

% pca on p
[coeff4, score4, LATENT4, TSQUARED4, EXPLAINED4, MU4] = pca(p4');
[coeff6, score6, LATENT6, TSQUARED6, EXPLAINED6, MU6] = pca(p6');
 
% plot in 2d of pca on p
figure('Name','pca 2d')
% plot(score4(:,1:2)*coeff4(:,1:2),'b*')
% hold on
% plot(score6(:,1),score6(:,2),'r*')
a = p4' * coeff4(:,1:2);
plot(a(:,1), a(:,2), 'b*')
hold on
b = p6' * coeff6(:,1:2);
plot(b(:,1), b(:,2), 'r*')
