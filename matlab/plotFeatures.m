function [ ] = plotFeatures( x )
% input: matrix x - each column is different feature data
% plot: feature j as a function of feature i in loglog scale
%       in subplot (j - column, i - row)
% no output

s = min(size(x));
for i = 1:min(size(x))
    for j = 1:min(size(x))
        Good = find((x(i,:) > 0) & (x(j,:) > 0));
        subplot(s,s,(i-1)*s+j)
        hold on
        loglog(log10(x(i,Good)), log10(x(j,Good)), '*')
    end
end

end
