clear
close all

% a - the graphs
a = dir('data/*data');
for n = 1:numel(a)
    % b - the features data
    b = dir( [ 'data/' a(n).name '/*data.txt'] );
    for m = 1:numel(b)
       x(n,m,:) = textread( [ 'data/' a(n).name '/' b(m).name ], '%f' );
    end
end

figure('Name','Consts')
plotConsts(x);

% index = [ 8 10; 8 11; 8 12; 8 13; 8 15];
% figure('Name','pca 2d')
% for n = 1:numel(a)
%     s = size(x);
%     plot2DPCA(reshape(x(n,:,:), s(2:3)), index)
%     hold on
% end
