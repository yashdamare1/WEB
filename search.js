function search()
        {

            let input= document.getElementById('search-key');
            let search=input.value.toUpperCase();
            let keystore=document.getElementById('key-list')
            let keyname= keystore.getElementsByTagName('div');

            for(var i=0;i<keyname.length;i++)
            {
                a=keyname[i].getElementsByTagName('ruby')[0];

                    if(a.innerHTML.toUpperCase().indexOf(search))
                    {
                        keyname[i].style.display="none";
                    }
                    else{
                        keyname[i].style.display="";
                    }
                
            }

        }

