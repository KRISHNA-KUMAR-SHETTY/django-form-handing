from django  import forms

class carform(forms.Form):
    id =forms.IntegerField(widget=forms.NumberInput(attrs={
        "placeholder":"enter the id"
    }))
    cname=forms.CharField(widget=forms.TextInput(attrs={
        "placeholder":"enter the car name"
    }))
    company=forms.CharField(widget=forms.TextInput(attrs={
        "placeholder":"enter the company name"
    }))
    transmission=forms.ChoiceField(choices=[["Manual","Manual"],["Automatic","Automatic"]])
    fueltype=forms.CharField(widget=forms.RadioSelect(choices=[["petrol","petrol"],["diesel","diesel"],["EV","EV"]]))
    price=forms.IntegerField()


    #form field validation

    def clean_cname(self):
        val= self.cleaned_data['cname']
        if len(val)<5:
            raise forms.ValidationError("car name should have atleast 3 characters")
        return val
    
    def clean_price(self):
        val= self.cleaned_data['price']
        if val<500000:
            raise forms.ValidationError('minimum price of a car must be 500000')
        return val
    
    #formobject validation
    
    # def clean(self):
    #     cleaned_data=super().clean()
    #     cname=cleaned_data['cname']
    #     if len(cname)<3:
    #         raise forms.ValidationError("car name should have atleast 3 characters")
    #     price=cleaned_data['price']
    #     if price<500000:
    #         raise forms.ValidationError('minimum price of a car must be 500000')
    #     return cleaned_data
    
    

class Update(forms.Form):
    id =forms.IntegerField(widget=forms.NumberInput(attrs={
        "placeholder":"enter the id"
    }))
    cname=forms.CharField(widget=forms.TextInput(attrs={
        "placeholder":"enter the car name"
    }))
    company=forms.CharField(widget=forms.TextInput(attrs={
        "placeholder":"enter the company name"
    }))
    transmission=forms.ChoiceField(choices=[["Manual","Manual"],["Automatic","Automatic"]])
    fueltype=forms.CharField(widget=forms.RadioSelect(choices=[["petrol","petrol"],["diesel","diesel"],["EV","EV"]]))
    price=forms.IntegerField()


