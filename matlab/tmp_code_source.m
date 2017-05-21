% %%
% clear
% close all
% a1=dir('*2004.txt');
% for i=1:numel(a1)
%     load(a1(i).name)
% end
% a1=dir('*2006.txt');
% for i=1:numel(a1)
%     load(a1(i).name)
% end
%%
x=[avg_deg_data_2006 ; cc_avg_shortest_path_data_2006 ; cc_num_data_2006; cc_max_size_data_2006 ; avg_clustering_data_2006 ; cc_avg_nodes_data_2006] ; 
x1=[avg_deg_data_2004 ;cc_avg_shortest_path_data_2004; cc_num_data_2004  ;cc_max_size_data_2004; avg_clustering_data_2004   ;cc_avg_nodes_data_2004];
%%
for i=1:5
%     for j=1:5
%         subplot(6,5,(i-1)*5+j)
%         loglog(x(i,:),x(j,:),'*')
%         hold on
%         loglog(x1(i,:),x1(j,:),'r*')
%     end
Good=find(x(i+1,:)>0);
beta(i,:)=regress(log10(x(i+1,Good))',[log10(x(1,Good)); ones(numel(Good),1)']')
Good=find(x1(i+1,:)>0);

beta1(i,:)=regress(log10(x1(i+1,Good))',[log10(x1(1,Good)); ones(numel(Good),1)']')

end
%%
for i=1:5
    Good=find(x(i+1,:)>0);
    z(i,:)=log10(x(i+1,:))-beta(i,1)*log10(x(1,:));
    Good=find(x1(i+1,:)>0);
    z1(i,:)=log10(x1(i+1,:))-beta1(i,1)*log10(x1(1,:));
end
     
for i=1:5
 for j=1:5
         subplot(5,5,(i-1)*5+j)
         plot(z(i,:),z(j,:),'*')
         hold on
         plot(z1(i,:),z1(j,:),'r*')
 end
end
%%
z(isinf(z))=0
z(isnan(z))=0
z1(isinf(z1))=0
z1(isnan(z1))=0
[coeff, score, LATENT, TSQUARED, EXPLAINED, MU] = pca(z');
[coeff1, score1, LATENT, TSQUARED, EXPLAINED, MU] = pca(z1');
%%
figure(5)
plot(score(:,1),score(:,2),'*')
hold on
plot(score1(:,1),score1(:,2),'r*')
