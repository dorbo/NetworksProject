
for tes = 1:numGraphs
    plot(a(flags(tes,1):flags(tes,2),1), a(flags(tes,1):flags(tes,2),2),'*');
    hold on
end

% xsss = log10(dataJI(find(idx(Good) == tes),2));
% ysss = beta(1) * xsss + beta(2);
% plot(xsss, ysss);
% 
% for tes = 1:numGraphs
%     plot(cJI(find(idx(Good) == tes)), 0,'*');
%     hold on
% end
