clear
% close all

% a - the graphs
a = dir('data/*data');
for n = 1:numel(a)
    % b - the features data
    b = dir( [ 'data/' a(n).name '/*data.txt'] );
    for m = 1:numel(b)
       x(n,m,:) = textread( [ 'data/' a(n).name '/' b(m).name ], '%f' );
    end
end

s = size(x);
check = zeros(numel(a), numel(b));
for n = 1: numel(a)
    check(n,:) = CheckZeros(reshape(x(n,:,:), s(2:3)), 50);
end
%%
checkAll = ones(1,numel(b));
for n = 1:numel(a)
   checkAll = checkAll & check(n,:);
end

index = [1 7; 2 7; 4 7; 5 7; 8 7; 5 8; 1 10; 3 11; 10 7];
sindex = max(size(index));
p = zeros(sindex,1);
a = zeros(1,2);
si = 0;

for n = 1:numel(a)
    x = reshape(x(n,find(checkAll),:), [numel(find(checkAll)), s(3)])
    s = min(size(x));

    % Good - index where log wouldn't be complex
    Good = ones(size(x(index(1,1),:)));
    for k = 1:sindex
        i = index(k,1);
        j = index(k,2);

        Good = Good & (x(i,:) > 0 & x(j,:) > 0);
    end
    Good = reshape(Good,[1 numel(Good)]);

    % linear regression of feature j as a function of feature i (in loglog)
    beta = zeros(s,s,2);
    z = zeros(s,s,numel(find(Good)));
    for i = 1:s
        for j = 1:s
            beta(i,j,:) = regress(log10(x(j, find(Good)))',[log10(x(i, find(Good))); ones(1,numel(find(Good)))]');

            % z(i,j,:) - the constant in the linear regression
            z(i,j,:) = log10(x(j,find(Good)) - beta(i,j,1) * log10(x(i,find(Good))));
        end
    end

    % p - 2d matrix of consts from relevant z info (acording to index)
    
    % p = zeros(sindex, max(size(find(Good))));
    for k = 1:sindex
        i = index(k,1);
        j = index(k,2);
        p(k,(si+1):(si+max(size(find(Good))))) = z(i,j,:);
    end
    
    % pca on p
    coeff = pca(p(1:sindex,(si+1):(si+max(size(find(Good)))))');
    a((si+1):(si+max(size(find(Good)))),1:2) = p(1:sindex,(si+1):(si+max(size(find(Good)))))' * coeff(:,1:2);
    
    plot(a(:,1), a(:,2), '*')
    hold on
    
    si = si + max(size(find(Good)));
    
    idx = kmeans(p',22);

    for k = 1:max(size(a))
        text(a(k,1),a(k,2),num2str(idx(k)));
    end

end
