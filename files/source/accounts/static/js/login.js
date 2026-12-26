const base_url = window.location.origin;

async function makeRequest(url, method, headers, body) {
    method = method || "GET"

    if (!headers){
        headers = {}
    }
    if (body) {
        body =  JSON.stringify(body);
    }


    let response = await fetch(url, {method, headers, body})

    if (response.ok){
        return await response.json();
    } else {
        let error = new Error(response.statusText);
        error.response = response;
        throw error;
    }
}

function onError(error) {
    console.log(error);
}


async function onSubmit(event){
    event.preventDefault();
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    console.log(username);
    console.log(password);

    try {
        let response = await makeRequest(base_url + url_login, "POST", {'Content-Type': 'application/json'}, {
            username, password
        })

        let token = response.token;
        localStorage.setItem('apiToken', token);
    } catch (error) {
            onError(error);
    }


    event.target.submit();

}


function onLoad() {
    const login_form = document.getElementById('login_form');
    login_form.addEventListener('submit', onSubmit);
}


window.addEventListener('load', onLoad);