/**
 * @param {number} x
 * @return {number}
 */
var sumOfTheDigitsOfHarshadNumber = function(x) {
    x=String(x)
    let sum=0;
    for(let i=0;i<x.length;i++){
        sum+=Number(x[i])
    }
    x=Number(x)
    if(x%sum===0){
        return sum 
    }
    return -1
};