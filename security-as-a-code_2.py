def security_as_a_code_product_lifecycle():
    # requirements phase
    define_requirements()
    model_security_threats()
    define_security_objectives_and_assumptions()
    
    # design phase
    define_use_cases()
    define_negative_scenarios()
    design_architecture() # include security monitor
    

    # implementation phase
    write_source_code()
    implement_auto_tests()
    define_security_policies()
    define_security_tests()

    # verification and validation
    conduct_tests() # including security

    # deployment
    deploy_to_prod()    

if security_as_a_code_product_lifecycle():
    collect_security_issues()
    # no critical issues found
    