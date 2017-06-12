% index - the pairs of features we use in pca
index = [ 8 10; 8 11; 8 12; 8 13; 8 15; 8 16];
for k = 1:max(size(index))
    i = index(k,1);
    j = index(k,2);

% k = 1;
% for i = 1:min(size(x))
%     for j = 1:min(size(x))
    % p - 2d matrix of consts from relevant z info (acording to index)
    p(k,:) = z(i,j,find(Good));
%    k = k + 1;
%    end
end

% pca on p
[coeff, score, LATENT, TSQUARED, EXPLAINED, MU] = pca(p');
 
% plot in 2d of pca on p
figure('Name','pca 2d')
a = p' * coeff(:,1:2);
plot(a(:,1), a(:,2), '*')