# Optional package check on synthetic ranks only. Requires survival and coxphf.
library(survival)
library(coxphf)
print(packageVersion("coxphf"))
# Five deaths. The remaining seven ranks are censoring times.
check_fit <- function(ref, hr, p, lower) {
  d <- data.frame(t=1:12, death=as.integer(1:12 %in% c(1,2,3,8,9)),
                  exposed=as.integer(!(1:12 %in% ref)))
  fit <- coxphf(Surv(t, death) ~ exposed, data=d, pl=TRUE, firth=TRUE, penalty=0.5)
  print(fit)
  ans <- c(exp(fit$coefficients[1]), fit$prob[1], fit$ci.lower[1], fit$ci.upper[1])
  print(ans)
  print(exp(ans[3:4]))
  stopifnot(round(ans[1],2)==hr, round(ans[2],3)==p,
            round(exp(ans[3]),2)==lower, is.finite(ans[4]), is.infinite(exp(ans[4])))
}
# Any equivalent censor ranks in the same gaps give identical risk sets.
check_fit(c(10,11),5.28,0.179,1.71)
check_fit(c(4,10,11,12),14.13,0.021,4.06)
