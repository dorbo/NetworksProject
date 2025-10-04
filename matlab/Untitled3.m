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
    
    s = size(x);
    beta = zeros(1,2);
    p = zeros(sindex,1);
    check = zeros(1);
    si = 0;
    flags = zeros(numel(graphs),2);
    sizes = zeros(numel(graphs),1);
    
    for n = 1:numel(graphs)
        y = reshape(x(n,:,1:snapsSize(n)), [s(2) snapsSize(n)]);
        Good = ones(size(y(index(1,1),:)));
        for k = 1:sindex
            i = index(k,1);
            j = index(k,2);
            if noGoodK(k) ~= 1
                Good = Good & (y(i,:) > 0 & y(j,:) > 0);
            end
        end
        
        for k = 1:sindex
            i = index(k,1);
            j = index(k,2);
            if noGoodK(k) ~= 1
                p(k,(si+1):(si+max(size(find(Good))))) = log10(y(j,find(Good))) - M(i,j) * log10(y(i,find(Good)));
            end
        end
        
%         figure(q)
%         % pca on p
%         coeff = pca(p(1:sindex,(si+1):(si+max(size(find(Good)))))');
%         a((si+1):(si+max(size(find(Good)))),1:3) = p(1:sindex,(si+1):(si+max(size(find(Good)))))' * coeff(:,1:3);
%     
%         plot(a((si+1):(si+max(size(find(Good)))),2), a((si+1):(si+max(size(find(Good)))),3), '*')
%         hold on
    
        check((si+1):(si+max(size(find(Good)))),1) = n * ones(max(size(find(Good))), 1);
        flags(n,:) = [si+1, si+max(size(find(Good)))];
        sizes(n) = max(size(find(Good)));
        si = si + max(size(find(Good)));
    end

    % idx = cluster(gm, a);
    idx = kmeans(p',numel(graphs));
    for k = 1:max(size(a))
        text(a(k,2),a(k,3),num2str(idx(k)));
    end
    
    xs(q) = str2double(bin.name(11:(numel(bin.name)-5)))/1000;
    fprintf('xs (%d) = %d\n', q, xs(q))
    ys(q) = CalcPercent( idx, sizes, flags );
    fprintf('ys (%d) = %f\n', q, ys(q))
    ss(q) = min(snapsSize);
    % clearvars -except xs ys ss binsdata q
end

% figure(1)
% plot(sort(xs), ys(sort(xs)))
figure(2)
plot(xs,ys, '*')