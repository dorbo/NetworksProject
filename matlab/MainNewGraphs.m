clear
% close all

graphs = dir('data/bins_size_989000_data/*data');
snapsSize = zeros(1,numel(graphs));
for n = 1:numel(graphs)
    b = dir( [ 'data/bins_size_989000_data/' graphs(n).name '/*data.txt'] );
    check = textread( [ 'data/bins_size_989000_data/' graphs(n).name '/' b(1).name ], '%f' );
    snapsSize(n) = numel(check);
end

maxSize = max(snapsSize);
x = zeros(numel(graphs), numel(b), maxSize);

for n = 1:numel(graphs)
    % b - the features data
    b = dir( [ 'data/bins_size_989000_data/' graphs(n).name '/*data.txt'] );
    for m = 1:numel(b)
       x(n,m,1:snapsSize(n)) = textread( [ 'data/bins_size_989000_data/' graphs(n).name '/' b(m).name ], '%f' );
    end
end

% print names of features
for m = 1:numel(b)
    disp(m)
    disp(b(m).name)
end

s = size(x);

%%
figure('Name','Features')
for n = 1:numel(graphs)
    plotFeatures(reshape(x(n,:,1:snapsSize(n)), [s(2) snapsSize(n)]));
end

%%
figure('Name','Consts')
for n = 1:numel(graphs)
    plotConsts(reshape(x(n,:,1:snapsSize(n)), [s(2) snapsSize(n)]));
end

%%
% index = [2, 1; 2, 3; 2, 6; 4, 6; 5, 6; 6, 1; 6, 3; 7, 1; 7, 3; 7, 4; 7,
% 6]; - index for snapshots by sec given

% index = [9 6; 9 7; 11 5; 11 6; 12 8; 13 5; 13 6; 14 5; 14 6; 15 5; 15 6; 16 5; 16 6; 17 5; 17 6];
index = ChooseIndex(x, snapsSize, 10);
figure('Name','pca 2d')
for n = 1:numel(graphs)
    plot2DPCA(reshape(x(n,:,1:snapsSize(n)), [s(2) snapsSize(n)]), index);
end

%%

% index = [9 6; 9 7; 11 5; 11 6; 12 8; 13 5; 13 6; 14 5; 14 6; 15 5; 15 6; 16 5; 16 6; 17 5; 17 6];
index = ChooseIndex(x, snapsSize, 10);
sindex = max(size(index));
beta = zeros(1,2);
p = zeros(sindex,1);
a = zeros(1,2);
check = zeros(1);
si = 0;
flags = zeros(numel(graphs),2);
sizes = zeros(numel(graphs),1);
for n = 1:numel(graphs)
    y = reshape(x(n,:,1:snapsSize(n)), [s(2) snapsSize(n)]);

    % Good - index where log wouldn't be complex
    Good = ones(size(y(index(1,1),:)));
    for k = 1:sindex
        i = index(k,1);
        j = index(k,2);

        Good = Good & (y(i,:) > 0 & y(j,:) > 0);
    end
    Good = reshape(Good,[1 numel(Good)]);

    % p - 2d matrix of consts from relevant z info (acording to index)
    
    for k = 1:sindex
        i = index(k,1);
        j = index(k,2);
        beta = regress(log10(y(j, find(Good)))',[log10(y(i, find(Good))); ones(1,numel(find(Good)))]');
        p(k,(si+1):(si+max(size(find(Good))))) = log10(y(j,find(Good))) - beta(1) * log10(y(i,find(Good)));
    end
    
    % pca on p
    coeff = pca(p(1:sindex,(si+1):(si+max(size(find(Good)))))');
    a((si+1):(si+max(size(find(Good)))),1:3) = p(1:sindex,(si+1):(si+max(size(find(Good)))))' * coeff(:,1:3);
    
    plot(a((si+1):(si+max(size(find(Good)))),2), a((si+1):(si+max(size(find(Good)))),3), '*')
    hold on
    
    check((si+1):(si+max(size(find(Good)))),1) = n * ones(max(size(find(Good))), 1);
    flags(n,:) = [si+1, si+max(size(find(Good)))];
    sizes(n) = max(size(find(Good)));
    si = si + max(size(find(Good)));
    
end

% GMModel = fitgmdist(p',4 , 'RegularizationValue',0.1);

% idx = cluster(gm, a);
idx = kmeans(p',numel(graphs));

for k = 1:max(size(a))
    text(a(k,2),a(k,3),num2str(idx(k)));
end
