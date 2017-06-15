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

s = size(x);

% figure('Name','Features')
% for n = 1: numel(a)
%     plotFeatures(reshape(x(n,:,:), s(2:3)));
% end
% 
% figure('Name','Consts')
% for n = 1:numel(a)
%     plotConsts(reshape(x(n,:,:), s(2:3)));
% end

% index = [8 5; 8 7; 8 10; 8 11; 8 12; 8 17; 8 18; 9 5; 9 8; 9 13; 9 15; 10 3; 10 4; 10 5; 15 8];
 index = [8 17; 9 5; 9 13; 8 11; 9 15; 8 12; 8 18; 10 3; 10 4; 8 5; 8 7; 8 10; 9 8;];
% index = [ 9 5; 9 8; 9 15; 10 3; 10 4; 15 8; 8 5; 8 7; 8 10; 8 11; 8 12; 8 17; 8 18; 10 5];
% nindex = [9 13;9 5; 9 8; 10 5]
% c = [1:13 15 17:19]

figure('Name', 'pca 2d')
for n = 1:numel(a)
    plot2DPCA(reshape(x(n,:,:), s(2:3)), index)
end

% figure('Name','pca 2d')
% for n = 1:numel(a)
%     plot2DPCA(reshape(x(n,:,:), s(2:3)), index)
% end
