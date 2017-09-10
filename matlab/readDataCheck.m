clear
close all

% a - the graphs
graphs = dir('data/*data');
graphs = graphs(1:20);
for n = 1:numel(graphs)
    % b - the features data
    b = dir( [ 'data/' graphs(n).name '/*data.txt'] );
    for m = 1:numel(b)
       allx(n,m,:) = textread( [ 'data/' graphs(n).name '/' b(m).name ], '%f' );
    end
end

sizeallx = size(allx);
check = zeros(numel(graphs), numel(b));
for n = 1: numel(graphs)
    check(n,:) = CheckZeros(reshape(allx(n,:,:), sizeallx(2:3)), 50);
end

checkAll = ones(1,numel(b));
for n = 1:numel(graphs)
   checkAll = checkAll & check(n,:);
end


index = [1 7; 2 7; 4 7; 5 7; 8 7; 5 8; 1 10; 3 11; 10 7];
index = [1 7; 2 7; 4 7; 5 7; 8 7; 1 10;  10 7];
sindex = max(size(index));
p = zeros(sindex,1);
a = zeros(1,2);
si = 0;
%%
for n = 1:numel(graphs)
    x = reshape(allx(n,find(checkAll),:), [numel(find(checkAll)), sizeallx(3)]);
    s = min(size(x));
    for jjj=1:19
        subplot(5,4,jjj)
        hist(squeeze(allx(n,jjj,:)));
    end
    pause
    % Good - index where log wouldn't be complex
    Good = ones(size(x(index(1,1),:)));
    for k = 1:sindex
        i = index(k,1);
        j = index(k,2);

        Good = Good & (x(i,:) > 0 & x(j,:) > 0);
    end
    Good = reshape(Good,[1 numel(Good)]);

    % p - 2d matrix of consts from relevant z info (acording to index)
    
    for k = 1:sindex
        i = index(k,1);
        j = index(k,2);
        beta(i,j,:) = regress(log10(x(j, find(Good)))',[log10(x(i, find(Good))); ones(1,numel(find(Good)))]');
        % checkkkkkkkkkkkkkkkkkkkkk = log10(x(j,find(Good)) - beta(i,j,1) * log10(x(i,find(Good))));
        % [ checkkkkkkkkkkkkkkkkkkkkk(1,1),i,j,n]
        p(k,(si+1):(si+max(size(find(Good))))) = log10(x(j,find(Good)) - beta(i,j,1) * log10(x(i,find(Good))));
    end
    
    % pca on p
    coeff = pca(p(1:sindex,(si+1):(si+max(size(find(Good)))))');
    a((si+1):(si+max(size(find(Good)))),1:3) = p(1:sindex,(si+1):(si+max(size(find(Good)))))' * coeff(:,1:3);
    
    plot(a((si+1):(si+max(size(find(Good)))),2), a((si+1):(si+max(size(find(Good)))),3), '*')
    hold on
    
    si = si + max(size(find(Good)));
    
end



% options = statset('Display','final');
% gm = fitgmdist(a,2,'Options',options)
% idx = cluster(gm, a);
% idx = kmeans(p',20);
%%

GMModel = fitgmdist(p([1:5, 7],:)',20, 'RegularizationValue',0.1);
% for k = 1:max(size(a))
%     text(a(k,1),a(k,2),num2str(idx(k)));
% end

%%
