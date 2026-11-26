function genera_figura_task_a(outDir)
% Figura 3.1: cinque medie di run; SD campionaria, non intervallo di confidenza.
base = fileparts(mfilename('fullpath'));
T = readtable(fullfile(base,'dati_grafici','tempi_per_replica.csv'),'TextType','string');
modes = ["local","remote"]; metrics = ["processing_ms","e2e_ms"];
V = zeros(5,2,2);
for m=1:2
    for k=1:2
        q=T(T.task=="a" & T.mode==modes(m) & T.metric==metrics(k),:);
        q=sortrows(q,'replicate');
        assert(height(q)==5 && isequal(q.replicate,(1:5)'), 'Attese cinque repliche distinte.');
        assert(all(q.requests==100),'Attese cento richieste per run.');
        V(:,m,k)=q.value;
    end
end
residuo=V(:,:,2)-V(:,:,1);
assert(all(residuo(:)>=0),'Residuo inatteso.');
mu=squeeze(mean(V,1)); sd=squeeze(std(V,0,1));
C=[0.0902 0.4078 0.6471; 0.8078 0.3490 0.1176];
f=figure('Color','w','Units','centimeters','Position',[2 2 21 8]);
tl=tiledlayout(f,1,3,'TileSpacing','compact','Padding','compact');
names={'Elaborazione','E2E Ubuntu'};
for k=1:2
    ax=nexttile(tl); hold(ax,'on');
    for m=1:2
        bar(ax,m,mu(m,k),0.6,'FaceColor',0.7+0.3*C(m,:),'EdgeColor',C(m,:));
        errorbar(ax,m,mu(m,k),sd(m,k),'k.','LineWidth',1,'CapSize',7);
        scatter(ax,m+linspace(-0.10,0.10,5)',V(:,m,k),20,C(m,:),'filled');
    end
    xticks(ax,[1 2]);xticklabels(ax,{'LOCAL','REMOTE'});xlim(ax,[0.4 2.6]);
    ylim(ax,[0 max(mu(:,k)+sd(:,k))*1.18]);ylabel(ax,'Tempo (ms)');title(ax,names{k});
    set(ax,'FontName','Arial','FontSize',9,'Box','off');grid(ax,'on');ax.XGrid='off';
end
ax=nexttile(tl); hold(ax,'on');
y=[mu(:,1),mean(residuo,1)'];
b=bar(ax,y,'stacked','BarWidth',0.6);b(1).FaceColor=[0.09 0.41 0.65];b(2).FaceColor=[0.80 0.86 0.89];
for m=1:2
    if y(m,1)<3
        text(ax,m,y(m,1)+0.8,sprintf('%.2f',y(m,1)), ...
            'HorizontalAlignment','center','VerticalAlignment','bottom','Color','k','FontSize',8);
    else
        text(ax,m,y(m,1)/2,sprintf('%.2f',y(m,1)), ...
            'HorizontalAlignment','center','VerticalAlignment','middle','Color','w','FontSize',8);
    end
    text(ax,m,y(m,1)+y(m,2)/2,sprintf('%.2f',y(m,2)),'HorizontalAlignment','center','FontSize',8);
    errorbar(ax,m,mu(m,2),sd(m,2),'k.','LineWidth',1,'CapSize',7);
end
xticks(ax,[1 2]);xticklabels(ax,{'LOCAL','REMOTE'});xlim(ax,[0.4 2.6]);ylim(ax,[0 48]);
ylabel(ax,'Tempo (ms)');title(ax,'Composizione E2E');
legend(ax, b, {'Elaborazione','Residuo E2E'},'Location','northoutside','FontSize',8);
set(ax,'FontName','Arial','FontSize',9,'Box','off');grid(ax,'on');ax.XGrid='off';
if nargin<1
    outDir=fullfile(base,['esportazione_' char(datetime('now','Format','yyyyMMdd_HHmmss_SSS'))]);
    mkdir(outDir);
end
out=outDir;
exportgraphics(f,fullfile(out,'g3_01_A_tempi.pdf'),'ContentType','vector');
exportgraphics(f,fullfile(out,'g3_01_A_tempi.png'),'Resolution',300);
savefig(f,fullfile(out,'g3_01_A_tempi.fig'));
S=table(modes',mu(:,1),mean(residuo,1)',mu(:,2),sd(:,2), ...
    'VariableNames',{'mode','processing_ms','residual_ms','e2e_ms','e2e_sd_ms'});
writetable(S,fullfile(out,'task_a_scomposizione.csv'));
disp(S);fprintf('Salvato in: %s\n',out);
end
