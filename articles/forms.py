from django import forms


class ArticleForm(forms.Form):
    title=forms.CharField(max_length=200)
    desc=forms.CharField(widget=forms.Textarea)
    image=forms.FileField()
    category=forms.IntegerField()
    
    
    def clean_title(self):
        title=self.cleaned_data.get('title')
        print(title)
        if not title.istitle():

            raise forms.ValidationError("titleda katta harf bo'lishi kerak! ")
        
        return title
        
    def clean(self):
        return super().clean()
    
 