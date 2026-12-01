// این تابع بازی را به صفحه مایکت می‌برد
function openMyketDetails(packageName) {
    var url = "myket://details?id=" + packageName;
    // برای فراخوانی اینتنت در اندروید از طریق WebView
    if (window.Android && window.Android.openMyket) {
        window.Android.openMyket(url);
    } else {
        // اگر در مرورگر معمولی بود، مایکت را باز کن
        window.location.href = url;
    }
}

// این تابع بازی را به صفحه نظرات مایکت می‌برد
function openMyketComment(packageName) {
    var url = "myket://comment?id=" + packageName;
    if (window.Android && window.Android.openMyket) {
        window.Android.openMyket(url);
    } else {
        window.location.href = url;
    }
}
