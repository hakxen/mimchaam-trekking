// Gallery functionality
document.addEventListener('DOMContentLoaded', function() {
    const collectionButtons = document.querySelectorAll('.collection-btn');
    const collectionSections = document.querySelectorAll('.collection-section');
    
    console.log('Gallery script loaded!');
    
    // Add click events to collection buttons
    collectionButtons.forEach(button => {
        button.addEventListener('click', function() {
            const collectionId = this.getAttribute('data-collection');
            console.log('Switching to:', collectionId);
            
            // Remove active class from all buttons
            collectionButtons.forEach(btn => btn.classList.remove('active'));
            
            // Remove active class from all sections
            collectionSections.forEach(section => section.classList.remove('active'));
            
            // Add active class to clicked button
            this.classList.add('active');
            
            // Add active class to target section
            const targetSection = document.getElementById(collectionId);
            if (targetSection) {
                targetSection.classList.add('active');
            }
        });
    });
});