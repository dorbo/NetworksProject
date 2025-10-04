function [] = KmeansPercent( )
%UNTITLED4 Summary of this function goes here
%   Detailed explanation goes here

binsdata = dir('data/*data');
xs = zeros(1, numel(binsdata));
ys = zeros(1, numel(binsdata));
for q = 1:numel(binsdata)
    if q == 40
        disp(q)
    end
    bin = binsdata(q);
    graphs = dir(['data/' binsdata(q).name '/*data']);
    snapsSize = zeros(1,numel(graphs));
    for n = 1:numel(graphs)
        b = dir( [ 'data/' binsdata(q).name '/' graphs(n).name '/*data.txt'] );
        check = textread( [ 'data/' binsdata(q).name '/' graphs(n).name '/' b(1).name ], '%f' );
        snapsSize(n) = numel(check);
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
    
    index = [9 6; 9 7; 11 5; 11 6; 13 8; 14 5; 14 6; 16 5; 16 6; 17 5; 17 6; 18 5; 18 6; 19 5; 19 6]; % for 19
    % index = [9 6; 9 7; 11 5; 11 6; 12 8; 13 5; 13 6; 14 5; 14 6; 15 5; 15 6; 16 5; 16 6; 17 5; 17 6]; % for 17
    index = ChooseIndex(x, snapsSize, 10);
    
    sindex = max(size(index));
    beta = zeros(1,2);
    p = zeros(sindex,1);
    check = zeros(1);
    si = 0;
    flags = zeros(numel(graphs),2);
    sizes = zeros(numel(graphs),1);
   
    for n = 1:numel(graphs)
        y = reshape(x(n,:,1:snapsSize(n)), [s(2) snapsSize(n)]);

        % Good - index where log wouldn't be complex
        noGoodK = (zeros(1,sindex));
        Good = ones(size(y(index(1,1),:)));
        for k = 1:sindex
            i = index(k,1);
            j = index(k,2);
            if numel(Good & (y(i,:) > 0 & y(j,:) > 0)) < 5
                noGoodK(k) = 1;
            else
                Good = Good & (y(i,:) > 0 & y(j,:) > 0);
            end
            disp(numel(find(Good)))
        end
        Good = reshape(Good,[1 numel(Good)]);

        % p - 2d matrix of consts from relevant z info (acording to index)

        for k = 1:sindex
            i = index(k,1);
            j = index(k,2);
            
            if noGoodK(k) ~= 1
                beta = regress(log10(y(j, find(Good)))',[log10(y(i, find(Good))); ones(1,numel(find(Good)))]');
                p(k,(si+1):(si+max(size(find(Good))))) = log10(y(j,find(Good))) - beta(1) * log10(y(i,find(Good)));
            end
        end
        % pca on p
        
        check((si+1):(si+max(size(find(Good)))),1) = n * ones(max(size(find(Good))), 1);
        flags(n,:) = [si+1, si+max(size(find(Good)))];
        sizes(n) = max(size(Good));
        si = si + max(size(find(Good)));

    end

    % GMModel = fitgmdist(p',4 , 'RegularizationValue',0.1);

    % idx = cluster(gm, a);
    idx = kmeans(p',numel(graphs));
    
    xs(q) = str2double(bin.name(11:(numel(bin.name)-5)));
    ys(q) = CalcPercent( idx, check, sizes, flags );
end

% figure(1)
% plot(sort(xs), ys(sort(xs)))
figure(2)
plot(xs,ys, '*')

end

