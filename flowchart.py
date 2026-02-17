from graphviz import Digraph

# Create a professional left-to-right graph
dot = Digraph(comment='PyDuino RAG Workflow', format='png')
dot.attr(rankdir='LR', size='14,6', bgcolor='white', margin='0.2')
dot.attr('node', shape='box', style='rounded,filled', fontname='Helvetica', fontsize='12', penwidth='1.5')
dot.attr('edge', fontname='Helvetica', fontsize='11', color='#555555', penwidth='1.2')

# Define nodes with PyDuino branding colors
dot.node('A', 'User Input\n(Question or Query)', fillcolor='#FFB74D', color='#E65100')      # Orange for user
dot.node('B', 'Web Search / Retrieval\n(Fetch Relevant Info)', fillcolor='#81C784', color='#388E3C')  # Green for retrieval
dot.node('C', 'AI Processing\n(Digest & Structure Data)', fillcolor='#64B5F6', color='#1565C0')      # Blue for AI
dot.node('D', 'AI Answers\n(Generate Response using RAG)', fillcolor='#BA68C8', color='#6A1B9A')   # Purple for output
dot.node('F', 'User Interaction\n(Display Answer & Next Query)', fillcolor='#FFD54F', color='#F57F17')  # Yellow for user feedback

# Define edges with professional styling
dot.edge('A', 'B', 'Query →', arrowsize='1.0')
dot.edge('B', 'C', 'Relevant Info →', arrowsize='1.0')
dot.edge('C', 'D', 'Structured Data →', arrowsize='1.0')
dot.edge('D', 'F', 'Generated Answer →', arrowsize='1.0')
dot.edge('F', 'A', 'Next Query →', style='dashed', color='#999999')  # Loop back

# Add cluster (optional) to highlight the AI processing stage
dot.attr('node', shape='folder', style='dashed')
dot.node('ClusterAI', 'PyDuino AI Engine', fillcolor='#F0F0F0', color='#999999')
dot.edge('B', 'ClusterAI', style='invis')
dot.edge('ClusterAI', 'C', style='invis')

# Render and view
dot.render(r'C:\Users\bismi\Download\pyduino\pyduino_rag_workflow_pro', view=True)
