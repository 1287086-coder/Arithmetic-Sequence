import streamlit as st

def generate_arithmetic_sequence(first_term, common_difference, num_terms):
    """
    Generate an arithmetic sequence given the first term, common difference, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_difference (float): The common difference between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: The arithmetic sequence as a list of numbers
    """
    sequence = []
    for i in range(num_terms):
        term = first_term + (i * common_difference)
        sequence.append(term)
    return sequence

def validate_inputs(first_term, common_difference, num_terms):
    """
    Validate user inputs for the arithmetic sequence generator.
    
    Returns:
        tuple: (is_valid, error_message)
    """
    if num_terms <= 0:
        return False, "Number of terms must be a positive integer."
    
    if num_terms > 1000:
        return False, "Number of terms is too large. Please enter a value less than or equal to 1000."
    
    return True, ""

def main():
    # Set page configuration
    st.set_page_config(
        page_title="Arithmetic Sequence Generator",
        page_icon="🔢",
        layout="centered"
    )
    
    # Main title
    st.title("🔢 Arithmetic Sequence Generator")
    
    # Description
    st.markdown("""
    Generate an arithmetic sequence by providing the first term, common difference, and number of terms.
    
    **Formula:** aₙ = a₁ + (n-1) × d
    - a₁ = first term
    - d = common difference
    - n = term position
    """)
    
    # Create input section
    st.header("Input Parameters")
    
    col1, col2 = st.columns(2)
    
    with col1:
        first_term = st.number_input(
            "First Term (a₁)",
            value=1.0,
            step=1.0,
            help="The first number in the sequence"
        )
        
        common_difference = st.number_input(
            "Common Difference (d)",
            value=1.0,
            step=1.0,
            help="The constant difference between consecutive terms"
        )
    
    with col2:
        num_terms = st.number_input(
            "Number of Terms (n)",
            min_value=1,
            max_value=1000,
            value=10,
            step=1,
            help="How many terms to generate (maximum 1000)"
        )
    
    # Generate sequence button
    if st.button("Generate Sequence", type="primary"):
        # Validate inputs
        is_valid, error_message = validate_inputs(first_term, common_difference, num_terms)
        
        if not is_valid:
            st.error(error_message)
        else:
            try:
                # Generate the arithmetic sequence
                sequence = generate_arithmetic_sequence(first_term, common_difference, num_terms)
                
                # Display results
                st.header("Generated Sequence")
                
                # Show sequence info
                st.info(f"**Sequence Details:**\n"
                       f"- First term: {first_term}\n"
                       f"- Common difference: {common_difference}\n"
                       f"- Number of terms: {num_terms}")
                
                # Display sequence in a nice format
                if len(sequence) <= 50:
                    # For smaller sequences, show all terms in one line
                    sequence_str = ", ".join([str(term) for term in sequence])
                    st.success(f"**Sequence:** {sequence_str}")
                else:
                    # For larger sequences, show in multiple lines
                    st.success("**Sequence:**")
                    
                    # Split into chunks of 10 terms per line for better readability
                    chunk_size = 10
                    for i in range(0, len(sequence), chunk_size):
                        chunk = sequence[i:i + chunk_size]
                        chunk_str = ", ".join([str(term) for term in chunk])
                        st.write(f"Terms {i+1}-{min(i+chunk_size, len(sequence))}: {chunk_str}")
                
                # Show additional information
                st.subheader("Additional Information")
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("First Term", sequence[0])
                
                with col2:
                    st.metric("Last Term", sequence[-1])
                
                with col3:
                    if len(sequence) > 1:
                        sequence_sum = sum(sequence)
                        st.metric("Sum of Terms", f"{sequence_sum:,.2f}")
                
                # Show the mathematical formula used
                st.subheader("Formula Used")
                if common_difference >= 0:
                    formula = f"aₙ = {first_term} + (n-1) × {common_difference}"
                else:
                    formula = f"aₙ = {first_term} + (n-1) × ({common_difference})"
                
                st.latex(formula)
                
                # Download option for large sequences
                if len(sequence) > 20:
                    sequence_text = "\n".join([f"Term {i+1}: {term}" for i, term in enumerate(sequence)])
                    st.download_button(
                        label="Download Sequence as Text File",
                        data=sequence_text,
                        file_name=f"arithmetic_sequence_{first_term}_{common_difference}_{num_terms}.txt",
                        mime="text/plain"
                    )
            
            except Exception as e:
                st.error(f"An error occurred while generating the sequence: {str(e)}")
    
    # Example section
    with st.expander("📚 Examples"):
        st.markdown("""
        **Example 1:** Natural Numbers
        - First term: 1
        - Common difference: 1
        - Number of terms: 10
        - Result: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
        
        **Example 2:** Even Numbers
        - First term: 2
        - Common difference: 2
        - Number of terms: 8
        - Result: 2, 4, 6, 8, 10, 12, 14, 16
        
        **Example 3:** Decreasing Sequence
        - First term: 100
        - Common difference: -5
        - Number of terms: 6
        - Result: 100, 95, 90, 85, 80, 75
        """)
    
    # Footer
    st.markdown("---")
    st.markdown("*Built with Streamlit* 🚀")

if __name__ == "__main__":
    main()
