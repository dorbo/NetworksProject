function [ ] = plotFeatures( x )
% input: matrix x - each column is different feature data
% plot: feature j as a function of feature i in loglog scale
%       in subplot (j - column, i - row)
% no output

s = min(size(x));
figure('Name','Features')
for i = 1:min(size(x))
    for j = 1:min(size(x))
        subplot(s,s,(i-1)*s+j)
        loglog(x(i,:), x(j,:), '*')
    end
end

end
