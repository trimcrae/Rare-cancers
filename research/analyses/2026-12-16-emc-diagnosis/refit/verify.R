# Reconstruct from the prior reported event risk sets and current appendix timing.
# The individual linkage remains hypothetical. Only group labels are used.
library(survival)
cat(R.version.string,"survival",as.character(packageVersion("survival")),"\n")
a <- read.csv("../model/appendix.csv")
n <- c(20,4,5,1,3)
confirmed <- c(3,1,1,0,1)
best <- as.numeric(table(factor(a$subtype[a$best=="PR"],levels=0:4)))
fp <- function(x) fisher.test(cbind(x,n-x))$p.value
choices <- unique(t(combn(a$subtype[a$best=="PR"],6,function(x) as.numeric(table(factor(x,levels=0:4))))))
stopifnot(nrow(choices)==8)
q <- c(fp(confirmed),fp(best),range(apply(choices,1,fp)))
cat("Five-way exact comparison, text, appendix, extremes of six within eight\n")
print(q)
stopifnot(all(round(q,4)==c(.7769,.5163,.1464,1)))
# Four conventional rows cannot be assigned to particular times. Keep the subtype positions only.
tt <- sort(c(a$interval_day[!a$row %in% c(5,13,27,31)],31,122,194,443))
g <- rep(0,33)
m <- which(a$subtype>0)
g[match(a$interval_day[m],tt)] <- a$subtype[m]
ev <- as.integer(33:1 %in% c(31,29,28,26,25,24,21,18,17,16,15,14,11,8,7,6,5,4,3,1))
stopifnot(sum(ev)==20,all(table(g)==n))
z <- data.frame(time=tt,event=ev,mes=as.integer(g==1),ded=as.integer(g==2),emc=as.integer(g==4),rare=as.integer(g>0))
run <- function(df,method) {
  # The isolated clear-cell observation contributes a constant in the limiting fit.
  fit <- coxph(Surv(time,event)~mes+ded+emc,data=df,ties=method)
  reduced <- coxph(Surv(time,event)~mes+ded,data=df,ties=method)
  lr <- 2*(fit$loglik[2]-reduced$loglik[2])
  c(exp(coef(fit)['emc']),exp(confint(fit)['emc',]),summary(fit)$coefficients['emc',5],LR=pchisq(lr,1,lower.tail=FALSE))
}
d <- z[g!=3,]
ordered <- run(d,'efron')
d$time[d$time==643] <- 642
results <- rbind(ordered,efron=run(d,'efron'),breslow=run(d,'breslow'),exact=run(d,'exact'))
colnames(results) <- c('HR','lower','upper','Wald','LR')
print(round(results,6))
stopifnot(all(round(ordered,2)==c(.31,.07,1.44,.14,.09)),round(results['exact','LR'],5)==.08413)
fit <- coxph(Surv(time,event)~rare,data=z)
stopifnot(round(summary(fit)$coefficients[5],5)==.08128)
cat("All other subtypes combined vs conventional, Wald",summary(fit)$coefficients[5],"\n")
for (i in c(0,4)){
 s <- survfit(Surv(time,event)~1,data=z[g==i,])
 cat("Group",i,"conditional six-month PFS",summary(s,times=180)$surv,"median days",summary(s)$table['median'],"\n")
}
# A 23-person separate paper. Values use published follow-up on a common clock.
b <- read.csv("../eleven/mayo.csv")
p <- function(z,large) {
 z$group <- large
 f <- survdiff(Surv(last_month,death)~group,data=z)
 z$met <- !is.na(z$metastasis_month)
 z$obs <- ifelse(z$met,z$metastasis_month,z$last_month)
 m <- survdiff(Surv(obs,met)~group,data=z)
 c(OS=f$pvalue,MFS=m$pvalue)
}
b2 <- subset(b,case!=3)
tests <- rbind(inclusive=p(b,b$size_cm>=10),strict=p(b,b$size_cm>10),example=p(b2,b2$size_cm>=10|b2$case==8))
print(round(tests,6))
stopifnot(all(round(tests[1,],5)==c(.00622,.01772)),all(round(tests[2,],5)==c(.19346,.18905)),all(round(tests[3,],3)==c(.033,.027)))
