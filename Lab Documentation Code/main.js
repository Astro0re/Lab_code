// Create Input variable based on the number of fields
document.querySelector('form').onsubmit = function (){
    {let fields = document.getElementById('F_ins').value;
    alert(`Creating documentation template for ${fields} number of fields.`);
    console.log(`Creating documentation template for ${fields} number of fields.`);

    let field_op = document.createElement('input');

    document.getElementById('Doc_for').append();

    for( let i = 0 ; i < fields; i++) {
        const field_name = document.createElement('h3');
        const field_i = document.createElement('input');

        field_name.contentEditable = true;
        field_name.id = `field_name${i}`;
        field_name.style.textJustify = this.autocapitalize;

        // Add means to name H3 element 

        // Specify data type;

        // Modify input display;

        field_i.type = 'input'
        field_i.id = `field_${i}`;
        field_i.placeholder = 'Input variable'
        field_i.required = true 

        document.getElementById('Doc_for').appendChild('field_name')
        document.getElementById('Doc_for').appendChild('field_i'); 
        document.getElementById('Doc_for').appendChild(document.createElement('br')); 
        }
    };

    document.getElementById('F_ins').value = '';


    return false;
}


function field_gen(fields) {
    for (let index = 0; index < array.length; index++) {
        const element = array[index];
        
        
    }
    document.createElement(field_op, <>
    <textarea placeholder=""> </textarea>
    </>)
    document.getElementById('').innerHTML
    
}
