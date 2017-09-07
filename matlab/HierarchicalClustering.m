function [ idx ] = HierarchicalClustering( x, index, a )
% input: matrix x - each column is different feature data,
%        index - pairs of i and j indexes tells which consts will consider
%        in pca
% plot: the constants in the linear regression of feature j as a
%       function of feature i (in loglog) in subplot (j - column, i - row)
% no output
s = min(size(x));
sindex = max(size(index));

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

% % ignoring inf and nan results
% Good = ones([1 1 numel(x(1,1,:))]);
% for k = 1:max(size(index))   
%     i = index(k,1);
%     j = index(k,2);
%     Good = Good & (~isinf(z(i,j,:))) & (~isnan(z(i,j,:)));
% end
% Good = reshape(Good,[1 numel(Good)]);

% p - 2d matrix of consts from relevant z info (acording to index)
p = zeros(sindex, max(size(find(Good))));
for k = 1:sindex
    i = index(k,1);
    j = index(k,2);
    p(k,:) = z(i,j,:);
end

% pca on p
coeff = pca(p');
 
% plot in 2d of pca on p
a = p' * coeff(:,1:2);
plot(a(:,1), a(:,2), '*')
hold on

idx = kmeans(p',22);

for k = 1:max(size(a))
    text(a(k,1),a(k,2),num2str(idx(k)));
end

end

