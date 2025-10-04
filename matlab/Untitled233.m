%%
clear

binsdata = dir('data/*data');
graphs = dir(['data/' binsdata(1).name '/*data']);
features = dir( [ 'data/' binsdata(1).name '/' graphs(1).name '/*data.txt'] );
numBins = numel(binsdata);
numGraphs = numel(graphs);
numFeatures = numel(features);
si = 0;

knownGraphs = 1:numBins;
index = zeros(numel(knownGraphs),30,2);
M = zeros(numel(knownGraphs),numFeatures,numFeatures);

for q = knownGraphs
    fprintf('q = %d', q)
    CV = zeros(numFeatures);
    for i = 1:numFeatures
        if i ~= 12 && i ~= 15
            for j = 1:numFeatures
                %fprintf('i = %d, j = %d\n', i, j);
                if j ~= 12 && j ~= 15
                    if i ~= j
                        si = 0;
                        for n = 1:numGraphs
                            checksize = textread( [ 'data/' binsdata(q).name '/' graphs(n).name '/' features(1).name ], '%f' );
                            si = si + numel(checksize);
                        end
                        dataJI = zeros(si,3);
                        idx = zeros(si,1); %%%                   
                        beta = zeros(2,1);
                        pos = 1;
                        for n = 1:numGraphs
                            dataI = textread( [ 'data/' binsdata(q).name '/' graphs(n).name '/' features(i).name ], '%f' );
                            dataJ = textread( [ 'data/' binsdata(q).name '/' graphs(n).name '/' features(j).name ], '%f' );
                            dataJI(pos:(pos + numel(dataJ) - 1),1) = dataJ;
                            dataJI(pos:(pos + numel(dataI) - 1),2) = dataI;
                            dataJI(pos:(pos + numel(dataI) - 1),3) = ones(numel(dataI),1);
                            idx(pos:(pos + numel(dataI) - 1),1) = n * ones(numel(dataI),1); %%%
                            pos = pos + numel(dataI);
                        end
                        Good = find(dataJI(:,1) > 0 & dataJI(:,2) >0);
                        beta = regress(log10(dataJI(Good,1)), [log10(dataJI(Good,2)) dataJI(Good,3)]);
                        M(q,i,j) = beta(1);
                        %fprintf('M(i,j) = %f\n', M(q,i,j));
                        
                        % cJI = zeros(max(size(dataIJ)),1);
                        cJI = log10(dataJI(Good,1)) - log10(dataJI(Good,2)) * M(q,i,j);
                        CV(i,j) = calculateCV(cJI, numGraphs, idx(Good)); %%%
                        %fprintf('CV(i,j) = %f\n', CV(i,j));
                        
                        index(q,:,:) =  chooseIndex(CV, 30);
                    end
                end
            end
        end
    end
end

sizeindex = size(index);
sindex = sizeindex(2);
%%
% find noGoodK
clearvars dataJI
xs = zeros(1, numel(binsdata));
ys = zeros(1, numel(binsdata));
ss = zeros(1, numel(binsdata));

noGoodK = zeros(numel(knownGraphs),sindex);
for q = 1:numBins
    fprintf('q = %d\n', q)
    graphs = dir(['data/' binsdata(q).name '/*data']);
    snapsSize = zeros(1,numel(graphs));
    for n = 1:numel(graphs)
        b = dir( [ 'data/' binsdata(q).name '/' graphs(n).name '/*data.txt'] );
        checksize = textread( [ 'data/' binsdata(q).name '/' graphs(n).name '/' b(1).name ], '%f' );
        snapsSize(n) = numel(checksize);
    end
    maxSize = max(snapsSize);
    
    x = zeros(numel(graphs), numel(b), maxSize);

    for n = 1:numel(graphs)
        % b - the features data
        b = dir( [ 'data/' binsdata(q).name '/' graphs(n).name '/*data.txt'] );
        for m = 1:numel(b)
           x(n,m,1:snapsSize(n)) = textread( [ 'data/' binsdata(q).name '/' graphs(n).name '/' b(m).name ], '%f' );
        end
    end
    
    s = size(x);
    
    for n = 1:numel(graphs)
        y = reshape(x(n,:,1:snapsSize(n)), [s(2) snapsSize(n)]);

        % Good - index where log wouldn't be complex
        Good = ones(size(y(index(q,1,1),:)));
        for k = 1:sindex
            i = index(q,k,1);
            j = index(q,k,2);
            if numel(find(Good & (y(i,:) > 0 & y(j,:) > 0))) < 5
                noGoodK(q,k) = 1;
            else
                Good = Good & (y(i,:) > 0 & y(j,:) > 0);
            end
        end
        Good = reshape(Good,[1 numel(Good)]);
    end
end

%%
% calculate precent of success
for q = 1:numBins
    fprintf('q = %d\n', q)
    bin = binsdata(q);
    graphs = dir(['data/' binsdata(q).name '/*data']);
    snapsSize = zeros(1,numel(graphs));
    for n = 1:numel(graphs)
        b = dir( [ 'data/' binsdata(q).name '/' graphs(n).name '/*data.txt'] );
        checksize = textread( [ 'data/' binsdata(q).name '/' graphs(n).name '/' b(1).name ], '%f' );
        snapsSize(n) = numel(checksize);
    end
    maxSize = max(snapsSize);
    
    x = zeros(numel(graphs), numel(b), maxSize);

    for n = 1:numel(graphs)
        % b - the features data
        b = dir( [ 'data/' binsdata(q).name '/' graphs(n).name '/*data.txt'] );
        for m = 1:numel(b)
           x(n,m,1:snapsSize(n)) = textread( [ 'data/' binsdata(q).name '/' graphs(n).name '/' b(m).name ], '%f' );
        end
    end
    
    a = zeros(sindex,1);
    s = size(x);
    beta = zeros(1,2);
    p = zeros(sindex,1);
    check = zeros(1);
    si = 0;
    flags = zeros(numel(graphs),2);
    sizes = zeros(numel(graphs),1);
    
    for n = 1:numel(graphs)
        y = reshape(x(n,:,1:snapsSize(n)), [s(2) snapsSize(n)]);
        Good = ones(size(y(index(q,1,1),:)));
        for k = 1:sindex
            i = index(q,k,1);
            j = index(q,k,2);
            if noGoodK(q,k) ~= 1
                Good = Good & (y(i,:) > 0 & y(j,:) > 0);
            end
        end
        
        for k = 1:sindex
            i = index(q,k,1);
            j = index(q,k,2);
            if noGoodK(q,k) ~= 1
                p(k,(si+1):(si+max(size(find(Good))))) = log10(y(j,find(Good))) - M(q,i,j) * log10(y(i,find(Good)));
            end
        end
        
        figure(q)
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

    % idx = cluster(gm, a);
    % idx = kmeans(p',numel(graphs));
    X= a(:,1:3)';
    k = 4;
    
    L = [];
    L1 = 0;

    while length(unique(L)) ~= k
    
        % The k-means++ initialization.
        C = X(:,1+round(rand*(size(X,2)-1)));
        L = ones(1,size(X,2));
        for i = 2:k
            D = X-C(:,L);
            D = cumsum(sqrt(dot(D,D,1)));
            if D(end) == 0, C(:,i:k) = X(:,ones(1,k-i+1)); return; end
            C(:,i) = X(:,find(rand < D/D(end),1));
            [~,L] = max(bsxfun(@minus,2*real(C'*X),dot(C,C,1).'));
        end

        % The k-means algorithm.
        while any(L ~= L1)
            L1 = L;
            for i = 1:k, l = L==i; C(:,i) = sum(X(:,l),2)/sum(l); end
            [~,L] = max(bsxfun(@minus,2*real(C'*X),dot(C,C,1).'),[],1);
        end
    end
    idx = L;
    for k = 1:max(size(a))
        text(a(k,2),a(k,3),num2str(idx(k)));
    end
    
    xs(q) = str2double(bin.name(11:(numel(bin.name)-5)))/1000;
    fprintf('xs (%d) = %d\n', q, xs(q))
    ys(q) = CalcPercent( idx, sizes, flags );
    fprintf('ys (%d) = %f\n', q, ys(q))
    ss(q) = min(snapsSize);
    % clearvars id
    % clearvars -except xs ys ss binsdata q
end

% figure(1)
% plot(sort(xs), ys(sort(xs)))
figure(2)
plot(xs,ys, '*')
% xlabale('Bins Size');
% ylable('Success Percent');
ax = gca;
ax.YLim = [0 100];