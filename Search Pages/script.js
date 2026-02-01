
    
  
    // function download(url, name, opts) {
    //   var xhr = new XMLHttpRequest();
    //   xhr.open('GET', url);
    //   xhr.responseType = 'blob';
  
    //   xhr.onload = function () {
    //     saveAs(xhr.response, name, opts);
    //   };
  
    //   xhr.onerror = function () {
    //     console.error('could not download file');
    //   };
  
    //   xhr.send();
    // }
  
    // function corsEnabled(url) {
    //   var xhr = new XMLHttpRequest(); // use sync to avoid popup blocker
  
    //   xhr.open('HEAD', url, false);
  
    //   try {
    //     xhr.send();
    //   } catch (e) {}
  
    //   return xhr.status >= 200 && xhr.status <= 299;
    // } // `a.click()` doesn't work for all browsers (#465)
  
  